import shutil
from pathlib import Path

import asyncpg
import pytest

from config import Connection
from tests import database, migrations
from tests.database import clean, connect, scratch
from tools import database as tools_db
from tools.database import client, diagnostic, psql
from tools.settings import Database

pytestmark = pytest.mark.asyncio


async def names(db: Database) -> set[str]:
    async with connect(db.migrator) as conn:
        return {row[0] for row in await conn.fetch("SELECT datname FROM pg_database")}


@pytest.mark.parametrize(
    ("case", "diagnostic"),
    [
        ("empty", "empty database migration failed"),
        ("upgrade", "previous schema migration failed"),
        ("early", "previous schema migration failed"),
        ("base_edit", "previous schema migration failed"),
        ("drift", "schema dump differs"),
        ("dump", "empty schema dump"),
        ("empty_result", "empty schema dump"),
        ("role", "test_app_ role"),
        ("schema_role", "test_app_ role"),
    ],
)
async def test_failure(
    server: Database,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    case: str,
    diagnostic: str,
) -> None:
    """AC-10 — real dbmate on both paths, including an incompatible prior schema."""
    root = shutil.copytree("db", tmp_path / "db")
    migration = root / "migrations/20990101000000_probe.sql"
    schema = root / "schema.sql"
    if case == "empty":
        migration.write_text("-- migrate:up\nINVALID SQL;\n-- migrate:down\n")
    elif case == "upgrade":

        def previous(directory: Path) -> None:
            (directory / "20000101000000_previous.sql").write_text(
                "-- migrate:up\nCREATE TABLE prior(id int);\n-- migrate:down\nDROP TABLE prior;\n"
            )

        monkeypatch.setattr(migrations, "previous", previous)
        migration.write_text("""-- migrate:up
DO $$BEGIN IF to_regclass('public.prior') IS NOT NULL THEN RAISE EXCEPTION 'incompatible'; END IF; END$$;
-- migrate:down
""")
    elif case == "early":
        monkeypatch.setenv("MIGRATION_BASE", "HEAD")
        (root / "migrations/20200101000000_early.sql").write_text(
            "-- migrate:up\nSELECT 1;\n-- migrate:down\nSELECT 1;\n"
        )
    elif case == "base_edit":

        def unedited(directory: Path) -> None:
            shutil.copytree("db/migrations", directory, dirs_exist_ok=True)

        monkeypatch.setattr(migrations, "previous", unedited)
        edited = next((root / "migrations").glob("*.sql"))
        edited.write_bytes(edited.read_bytes() + b"\n-- edited after merge\n")
    elif case == "drift":
        schema.write_bytes(schema.read_bytes() + b"-- drift")
    elif case == "empty_result":
        monkeypatch.setattr(migrations, "dump", lambda _: b"")
    elif case == "dump":
        monkeypatch.setattr(tools_db, "client", lambda *_: b"")
    else:
        (migration if case == "role" else schema).write_text("-- test_app_runtime")
    before = await names(server)
    with pytest.raises((ValueError, RuntimeError), match=diagnostic) as error:
        await migrations.validate(server, root)
    if case == "early":
        reason = str(error.value.__cause__)
        assert "20200101000000" in reason and "out of order" in reason
    if case == "base_edit":
        assert str(error.value.__cause__) == "base migration changed"
    if case == "empty":
        assert "42601" in str(error.value.__cause__)
    if case == "upgrade":
        assert "incompatible" in str(error.value.__cause__)
        assert "dbmate failed" in str(error.value.__cause__)
    assert await names(server) == before


async def test_validation(
    server: Database, sandbox: Database, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC-8 AC-10 AC-11 ST-4"""
    before = await names(server)
    await migrations.validate(server)
    # Simulate misrouting to another disposable database. Keep the claimed
    # identity unchanged so the real guard must check current_database().
    monkeypatch.setattr(database, "connect", lambda _: connect(sandbox.migrator))
    with pytest.raises(ValueError, match="identity"):
        await clean(server)
    with pytest.raises(ValueError, match="identity"):
        async with scratch(server):
            pytest.fail("unguarded scratch")
    with pytest.raises(ValueError, match="identity"):
        await migrations.validate(server)
    assert await names(server) == before


async def test_drop_guard(server: Database, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC-11 ST-4 CR-6 — refuse teardown, verify survival, then clean up safely."""
    before = await names(server)
    name = None
    original = database.guard

    async def refuse(c: Connection, conn: asyncpg.Connection) -> None:
        await original(c, conn)
        raise ValueError("refused at teardown")

    try:
        with pytest.raises(ValueError, match="refused at teardown"):
            async with scratch(server, migrated=False) as db:
                name = db.migrator.database
                monkeypatch.setattr(database, "guard", refuse)
        assert name in await names(server)
    finally:
        if name and name not in before and name in await names(server):
            async with connect(server.migrator) as conn:
                await original(server.migrator, conn)
                await conn.execute(f"DROP DATABASE {name}")
    assert await names(server) == before


async def test_diagnostics(server: Database) -> None:
    """CR-7 — preserve tool errors without leaking passwords or addresses."""
    with pytest.raises(RuntimeError, match="syntax error"):
        psql(server.migrator, "INVALID SQL")
    with pytest.raises(RuntimeError, match="invalid|unrecognized"):
        client(server.migrator, "pg_dump", "--invalid-option")
    assert (
        diagnostic(
            b"failure postgres://u:key%2Ftoken@host/db key/token key%2Ftoken",
            "key/token",
        )
        == "failure [redacted URL] [redacted] [redacted]"
    )


async def test_previous(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC-10 migration FR-2 — exercise git ls-tree and git show on a populated base."""
    monkeypatch.setenv("MIGRATION_BASE", "HEAD")
    migrations.previous(tmp_path)
    first = Path("db/migrations/20261215011852_public_schema_privileges.sql")
    assert (tmp_path / first.name).read_bytes() == first.read_bytes()


async def test_write_schema(
    server: Database, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC-8 AC-10 QA-2 — write to a temporary tree and keep it intact on empty output."""
    root = shutil.copytree("db", tmp_path / "db")
    schema = root / "schema.sql"
    schema.write_bytes(b"stale")
    before = await names(server)
    await migrations.validate(server, root, write=True)
    expected = Path("db/schema.sql").read_bytes()
    assert schema.read_bytes() == expected

    def empty(c: Connection, program: str, *args: str) -> bytes:
        assert program == "pg_dump"
        return b""

    monkeypatch.setattr(tools_db, "client", empty)
    with pytest.raises(RuntimeError, match="empty schema dump"):
        tools_db.dump(server.migrator)
    with pytest.raises(RuntimeError, match="empty schema dump"):
        await migrations.validate(server, root, write=True)
    assert schema.read_bytes() == expected
    assert await names(server) == before
