import asyncio
import socket
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import replace
from pathlib import Path

import asyncpg
import pytest

from config import Connection
from engine.commands import DatabaseFault
from engine.data_access.pool import Pool
from engine.transaction import transaction
from tests.database import clean, connect, guard
from tools.settings import Database

pytestmark = pytest.mark.asyncio


@asynccontextmanager
async def opened(c: Connection) -> AsyncIterator[Pool]:
    pool = Pool(c)
    await pool.open()
    try:
        yield pool
    finally:
        await pool.close()


async def table(db: Database) -> None:
    async with connect(db.migrator) as owner:
        await owner.execute("""CREATE TABLE probe(id int PRIMARY KEY);
        GRANT INSERT, SELECT ON probe TO app_runtime""")


async def test_commit_and_rollback(sandbox: Database) -> None:
    """AC-14 AC-16"""
    await table(sandbox)
    async with opened(replace(sandbox.runtime, size=1)) as pool:
        async with transaction(pool) as conn:
            pid = conn.get_server_pid()
            await conn.execute("INSERT INTO probe VALUES ($1)", 1)
        async with connect(sandbox.runtime) as reader:
            assert await reader.fetchval("SELECT id FROM probe") == 1
        with pytest.raises(DatabaseFault) as error:
            async with transaction(pool) as conn:
                await conn.execute("INSERT INTO probe VALUES ($1)", 2)
                await conn.execute("INSERT INTO probe VALUES ($1)", 1)
        assert error.value.kind == "defect"
        assert (
            error.value.sqlstate == "23505" and error.value.constraint == "probe_pkey"
        )
        assert error.value.table == "probe"
        assert error.value.__context__ is error.value.__cause__ is None
        with pytest.raises(DatabaseFault) as denied:
            async with transaction(pool) as conn:
                await conn.execute("SELECT * FROM schema_migrations")
        assert (denied.value.kind, denied.value.sqlstate) == ("defect", "42501")
        async with transaction(pool) as conn:
            assert conn.get_server_pid() == pid
            assert await conn.fetchval("SELECT count(*) FROM probe") == 1


@pytest.mark.parametrize(
    ("limit", "code"),
    [
        ("lock_timeout", "55P03"),
        ("statement_timeout", "57014"),
        ("idle_in_transaction_session_timeout", None),
    ],
)
async def test_timeouts(sandbox: Database, limit: str, code: str | None) -> None:
    """AC-14 AC-15 ST-14"""
    await table(sandbox)
    async with (
        opened(replace(sandbox.runtime, size=1, options={limit: "200ms"})) as pool,
        connect(sandbox.runtime) as helper,
    ):
        async with helper.transaction():
            await helper.execute("INSERT INTO probe VALUES ($1)", 1)
            with pytest.raises(DatabaseFault) as error:
                async with transaction(pool) as conn:
                    await conn.execute("INSERT INTO probe VALUES ($1)", 2)
                    if limit == "lock_timeout":
                        await conn.execute("INSERT INTO probe VALUES ($1)", 1)
                    elif limit == "statement_timeout":
                        await conn.execute("SELECT pg_sleep(3)")
                    else:
                        async with asyncio.timeout(3):
                            while not conn.is_closed():
                                await asyncio.sleep(0.02)
                        await conn.execute("SELECT 1")
            assert error.value.kind == "unavailable"
            assert error.value.sqlstate == code
        async with transaction(pool) as conn:
            assert await conn.fetchval("SELECT count(*) FROM probe WHERE id=$1", 2) == 0


async def test_lost_connection(database: Database) -> None:
    """AC-14 — rollback cannot complete after termination."""
    async with (
        opened(replace(database.runtime, size=1)) as pool,
        connect(database.runtime) as helper,
    ):
        with pytest.raises(DatabaseFault) as error:
            async with transaction(pool) as conn:
                pid = conn.get_server_pid()
                await guard(database.runtime, helper)
                assert await helper.fetchval(
                    "SELECT pg_terminate_backend($1,2000)", pid
                )
                await conn.execute("SELECT 1")
        assert error.value.kind == "unavailable"
        async with transaction(pool) as conn:
            assert conn.get_server_pid() != pid


async def test_pool_limit(database: Database) -> None:
    """AC-15 ST-14"""
    async with (
        opened(replace(database.runtime, size=1, wait_timeout=0.2)) as pool,
        transaction(pool),
    ):
        async with asyncio.timeout(1):
            with pytest.raises(DatabaseFault) as error:
                async with transaction(pool):
                    pytest.fail("pool capacity exceeded")
        assert error.value.kind == "unavailable"


async def test_unreachable(database: Database) -> None:
    """AC-15 — an unused local port held without listening."""
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        async with (
            asyncio.timeout(1),
            opened(
                replace(
                    database.runtime, port=sock.getsockname()[1], connect_timeout=0.2
                )
            ) as pool,
        ):
            with pytest.raises(DatabaseFault) as error:
                async with transaction(pool):
                    pytest.fail("unexpected connection")
            assert error.value.kind == "unavailable"


async def test_seen_waiting(sandbox: Database) -> None:
    """AC-16 VO-3 — wait for evidence of contention before release."""
    await table(sandbox)
    async with (
        opened(sandbox.runtime) as pool,
        connect(sandbox.migrator) as holder,
        connect(sandbox.runtime) as watcher,
    ):

        async def write() -> None:
            async with transaction(pool) as conn:
                await conn.execute("INSERT INTO probe VALUES ($1)", 1)

        async with asyncio.TaskGroup() as group, holder.transaction():
            await holder.execute("LOCK TABLE probe IN SHARE MODE")
            task = group.create_task(write())
            async with asyncio.timeout(4):
                while not await watcher.fetchval("""SELECT EXISTS(SELECT FROM pg_stat_activity
                    WHERE datname=current_database() AND application_name='engine' AND wait_event_type='Lock')"""):
                    await asyncio.sleep(0.01)
            assert not task.done()
            assert await holder.fetchval(
                """SELECT wait_event_type IS NULL FROM pg_stat_activity
                WHERE datname=current_database() AND usename='test_app_runtime' AND pid<>$1""",
                watcher.get_server_pid(),
            )
        assert await watcher.fetchval("SELECT count(*) FROM probe") == 1


async def test_ten_sessions(pool: Pool) -> None:
    """AC-16"""
    gate = asyncio.Barrier(10)

    async def work() -> int:
        async with transaction(pool) as conn:
            pid = conn.get_server_pid()
            await gate.wait()
            return pid

    async with asyncio.timeout(5):
        assert len(set(await asyncio.gather(*(work() for _ in range(10))))) == 10
    for path in Path("engine").rglob("*.py"):
        assert not any(
            word in path.read_text() for word in ["sleep(", "test_", "pytest"]
        )


@pytest.mark.parametrize("role", ["migrator", "runtime"])
async def test_clean(sandbox: Database, role: str) -> None:
    """AC-17"""
    async with connect(sandbox.migrator) as owner:
        await owner.execute("""CREATE TABLE a(id int GENERATED ALWAYS AS IDENTITY PRIMARY KEY);
            CREATE TABLE b(id int GENERATED ALWAYS AS IDENTITY, parent int REFERENCES a);
            GRANT SELECT ON a TO app_runtime;
            INSERT INTO a DEFAULT VALUES; INSERT INTO b(parent) SELECT id FROM a""")
        versions = await owner.fetch("SELECT version FROM schema_migrations")
        assert versions
        c = sandbox.runtime if role == "runtime" else sandbox.migrator
        async with connect(c) as blocker, blocker.transaction():
            await blocker.execute("SELECT * FROM a")
            async with asyncio.timeout(5):
                with pytest.raises(RuntimeError, match=str(blocker.get_server_pid())):
                    await clean(sandbox)
        await clean(sandbox)
        assert (
            await owner.fetchval(
                "SELECT (SELECT count(*) FROM a)+(SELECT count(*) FROM b)"
            )
            == 0
        )
        assert await owner.fetchval("INSERT INTO a DEFAULT VALUES RETURNING id") == 1
        assert await owner.fetchval("INSERT INTO b DEFAULT VALUES RETURNING id") == 1
        assert await owner.fetch("SELECT version FROM schema_migrations") == versions


async def test_failed_rollback(
    database: Database, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC-14 — fail rollback while the connection is still live."""

    async def broken_rollback(self: object, sql: str) -> str:
        assert sql == "ROLLBACK"
        raise asyncpg.InterfaceError("synthetic-marker")

    async with opened(replace(database.runtime, size=1)) as pool:
        with pytest.raises(DatabaseFault) as error:
            async with transaction(pool) as conn:
                pid = conn.get_server_pid()
                monkeypatch.setattr(type(conn), "execute", broken_rollback)
                raise asyncpg.PostgresError.new(
                    {
                        "C": "40P01",
                        "M": "synthetic-marker",
                        "D": "synthetic-marker",
                        "H": "synthetic-marker",
                    }
                )
        monkeypatch.undo()
        assert error.value.kind == "defect" and error.value.sqlstate == "40P01"
        assert "synthetic-marker" not in repr((error.value, vars(error.value)))
        assert error.value.__context__ is error.value.__cause__ is None
        async with transaction(pool) as conn:
            assert conn.get_server_pid() != pid


@pytest.mark.parametrize(
    "original", [FileNotFoundError("menu.json"), TimeoutError("http call")]
)
async def test_caller_error(sandbox: Database, original: OSError) -> None:
    """AC-14 CR-1"""
    await table(sandbox)
    async with opened(sandbox.runtime) as pool:
        with pytest.raises(type(original)) as caught:
            async with transaction(pool) as conn:
                await conn.execute("INSERT INTO probe VALUES ($1)", 1)
                raise original
        assert caught.value is original
        async with transaction(pool) as conn:
            assert await conn.fetchval("SELECT count(*) FROM probe") == 0


async def test_aborted_commit(sandbox: Database) -> None:
    """AC-14 CR-3"""
    await table(sandbox)
    async with opened(sandbox.runtime) as pool:
        with pytest.raises(DatabaseFault) as error:
            async with transaction(pool) as conn:
                await conn.execute("INSERT INTO probe VALUES ($1)", 1)
                with pytest.raises(asyncpg.UniqueViolationError):
                    await conn.execute("INSERT INTO probe VALUES ($1)", 1)
        assert error.value.kind == "defect"
        async with transaction(pool) as conn:
            assert await conn.fetchval("SELECT count(*) FROM probe") == 0


@pytest.mark.parametrize(
    "original",
    [
        asyncpg.PostgresError("synthetic-marker"),
        asyncpg.InterfaceError("closed synthetic-marker"),
    ],
)
async def test_driver_error_without_code(pool: Pool, original: Exception) -> None:
    """AC-14 CR-4 CR-5 — the connection is open regardless of the message."""
    with pytest.raises(DatabaseFault) as error:
        async with transaction(pool) as conn:
            assert not conn.is_closed()
            raise original
    assert error.value.kind == "defect"
    assert error.value.sqlstate is None
    assert error.value.__context__ is error.value.__cause__ is None
    assert "synthetic-marker" not in repr((error.value, vars(error.value)))


async def test_silent_server(database: Database) -> None:
    """AC-15 ST-14 QA-1 — complete TCP setup but never answer PostgreSQL startup."""
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        listener.setblocking(False)
        limit = 0.25
        setting = replace(
            database.runtime,
            port=listener.getsockname()[1],
            connect_timeout=limit,
            wait_timeout=5,
        )
        async with opened(setting) as pool, asyncio.timeout(1):
            loop = asyncio.get_running_loop()
            start = loop.time()
            with pytest.raises(DatabaseFault) as error:
                async with transaction(pool):
                    pytest.fail("silent server completed startup")
            elapsed = loop.time() - start
            assert error.value.kind == "unavailable"
            assert limit * 0.8 <= elapsed < limit + 0.4
            peer, _ = listener.accept()
            peer.close()
