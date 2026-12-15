import shutil
from dataclasses import replace
from pathlib import Path

import asyncpg
import pytest

from config import Connection
from tests import database, migrations
from tests.database import clean, connect, scratch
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
        ("base_edit", "previous schema migration failed"),
        ("drift", "schema dump differs"),
        ("dump", "empty schema dump"),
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
    elif case == "base_edit":

        def unedited(directory: Path) -> None:
            shutil.copytree("db/migrations", directory, dirs_exist_ok=True)

        monkeypatch.setattr(migrations, "previous", unedited)
        edited = next((root / "migrations").glob("*.sql"))
        edited.write_bytes(edited.read_bytes() + b"\n-- edited after merge\n")
    elif case == "drift":
        schema.write_bytes(schema.read_bytes() + b"-- drift")
    elif case == "dump":
        monkeypatch.setattr(migrations, "dump", lambda _: b"")
    else:
        (migration if case == "role" else schema).write_text("-- test_app_runtime")
    before = await names(server)
    with pytest.raises((ValueError, RuntimeError), match=diagnostic) as error:
        await migrations.validate(server, root)
    if case == "base_edit":
        assert str(error.value.__cause__) == "base migration changed"
    if case == "empty":
        assert "42601" in str(error.value.__cause__)
    if case == "upgrade":
        assert "incompatible" in str(error.value.__cause__)
        assert "dbmate failed" in str(error.value.__cause__)
    assert await names(server) == before


async def test_validation(server: Database) -> None:
    """AC-8 AC-10 AC-11 ST-4"""
    before = await names(server)
    await migrations.validate(server)
    wrong = replace(server, migrator=replace(server.migrator, database="postgres"))
    with pytest.raises(ValueError, match="identity"):
        await clean(wrong)
    with pytest.raises(ValueError, match="identity"):
        async with scratch(wrong):
            pytest.fail("unguarded scratch")
    with pytest.raises(ValueError, match="identity"):
        await migrations.validate(wrong)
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
