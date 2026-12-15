from dataclasses import replace
from pathlib import Path

import asyncpg
import pytest

from tests.database import connect, guard
from tools.database import dump, psql, setup
from tools.settings import Database

pytestmark = pytest.mark.asyncio


async def test_setup(server: Database) -> None:
    """AC-1 AC-4 AC-5 VO-2 VO-5 VO-7 — snapshot before and after setup."""
    admin = server.admin
    attributes = """SELECT rolname,rolsuper,rolcreaterole,rolreplication,rolbypassrls,
        rolcreatedb,rolcanlogin,rolpassword IS NULL,(SELECT rolconfig FROM pg_roles WHERE pg_roles.oid=pg_authid.oid)
        FROM pg_authid WHERE rolname NOT LIKE 'pg_%' ORDER BY rolname"""
    membership = """SELECT roleid::regrole,member::regrole,inherit_option,set_option,admin_option
        FROM pg_auth_members ORDER BY 1,2"""
    before = psql(admin, attributes), psql(admin, membership)
    setup(server)
    assert before == (psql(admin, attributes), psql(admin, membership))
    rows = before[0].splitlines()
    assert len(rows) == 4
    assert "app_runtime|f|f|f|f|f|f|t|" in rows
    assert "test_app_migrator|f|f|f|f|t|t|f|" in rows
    assert any(row.startswith("test_app_runtime|f|f|f|f|f|t|f|") for row in rows)
    # PostgreSQL ships three pg_monitor memberships even before setup.
    assert set(before[1].splitlines()) == {
        "app_runtime|test_app_runtime|t|f|f",
        "pg_read_all_settings|pg_monitor|t|t|f",
        "pg_read_all_stats|pg_monitor|t|t|f",
        "pg_stat_scan_tables|pg_monitor|t|t|f",
    }
    assert psql(admin, "SHOW log_error_verbosity") == "terse"
    assert psql(admin, "SHOW server_encoding") == "UTF8"
    assert psql(admin, "SHOW server_version_num").startswith("18")
    assert (
        psql(
            admin,
            "SELECT count(*) FROM pg_shdepend WHERE refclassid='pg_authid'::regclass AND refobjid='app_runtime'::regrole AND deptype='o'",
        )
        == "0"
    )
    for credential, expected in [
        (server.migrator, ["0"] * 3),
        (server.runtime, ["5s", "10s", "15s"]),
    ]:
        assert (
            psql(
                credential,
                "SHOW lock_timeout; SHOW statement_timeout; SHOW idle_in_transaction_session_timeout;",
            ).splitlines()
            == expected
        )
    assert psql(server.runtime, "SET lock_timeout='20s'; SHOW lock_timeout") == "20s"


@pytest.mark.parametrize("target", ["server", "database", "sandbox"])
async def test_database_acl(
    target: str, server: Database, database: Database, sandbox: Database
) -> None:
    """AC-4 AC-9"""
    db = {"server": server, "database": database, "sandbox": sandbox}[target]
    if target == "server":
        assert db.migrator.database == db.runtime.database == "restaurant_test"
    async with connect(db.migrator) as conn:
        assert (
            await conn.fetchval(
                "SELECT datdba::regrole::text FROM pg_database WHERE datname=current_database()"
            )
            == "test_app_migrator"
        )
        assert (
            await conn.fetchval(
                "SELECT tableowner FROM pg_tables WHERE tablename='schema_migrations'"
            )
            == "test_app_migrator"
        )
        grants = await conn.fetch("""SELECT grantee::regrole::text, privilege_type, grantor::regrole::text
            FROM pg_database, LATERAL aclexplode(datacl)
            WHERE datname=current_database() AND grantee<>datdba""")
        assert [tuple(g) for g in grants] == [
            ("app_runtime", "CONNECT", "test_app_migrator")
        ]
    if target == "server":
        return  # Only disposable run and scratch databases get DDL probes.
    async with connect(db.runtime) as conn:
        assert await conn.fetchval(
            "SELECT to_regclass('public.schema_migrations') IS NOT NULL"
        )
        for sql in (
            "CREATE TABLE public.probe(id int)",
            "CREATE TEMP TABLE probe(id int)",
            "SELECT * FROM schema_migrations",
        ):
            with pytest.raises(asyncpg.InsufficientPrivilegeError):
                await conn.execute(sql)


@pytest.mark.parametrize(
    "sql",
    [
        "ALTER TABLE probe ADD COLUMN other int",
        "TRUNCATE probe",
        "DROP TABLE probe",
        "ALTER TABLE probe DISABLE TRIGGER ALL",
        "SET session_replication_role = replica",
        "CREATE ROLE forbidden_probe",
        "CREATE DATABASE restaurant_test_forbidden",
        "SET ROLE app_runtime",
        "SET ROLE test_app_migrator",
        "SET SESSION AUTHORIZATION test_app_migrator",
    ],
)
async def test_denied(sandbox: Database, sql: str) -> None:
    """AC-12 ST-13"""
    async with connect(sandbox.migrator) as owner:
        await owner.execute(
            "CREATE TABLE probe(id int); GRANT SELECT,INSERT ON probe TO app_runtime"
        )
    async with connect(sandbox.runtime) as conn:
        await guard(sandbox.runtime, conn)
        with pytest.raises(asyncpg.InsufficientPrivilegeError):
            await conn.execute(sql)
        assert await conn.execute("INSERT INTO probe VALUES ($1)", 1) == "INSERT 0 1"


async def test_identity_trigger(sandbox: Database) -> None:
    """AC-12 AC-13 VO-4 VO-5"""
    async with connect(sandbox.migrator) as owner:
        await owner.execute("""CREATE TABLE probe(id int GENERATED ALWAYS AS IDENTITY, fired bool DEFAULT false);
        CREATE FUNCTION mark() RETURNS trigger LANGUAGE plpgsql AS $$BEGIN NEW.fired=true; RETURN NEW; END$$;
        CREATE TRIGGER mark BEFORE INSERT ON probe FOR EACH ROW EXECUTE FUNCTION mark();
        GRANT SELECT,INSERT ON probe TO app_runtime""")
        assert (
            await owner.fetchval(
                "SELECT tableowner FROM pg_tables WHERE tablename='probe'"
            )
            == "test_app_migrator"
        )
        assert (
            await owner.fetchval(
                "SELECT DISTINCT grantor FROM information_schema.role_table_grants WHERE table_name='probe' AND grantee='app_runtime'"
            )
            == "test_app_migrator"
        )
    async with connect(sandbox.runtime) as conn:
        assert not await conn.fetchval(
            "SELECT has_sequence_privilege('probe_id_seq','USAGE,SELECT,UPDATE')"
        )
        assert await conn.fetchval("INSERT INTO probe DEFAULT VALUES RETURNING fired")
        with pytest.raises(asyncpg.InsufficientPrivilegeError):
            await conn.execute("ALTER TABLE probe DISABLE TRIGGER mark")


async def test_guard(server: Database) -> None:
    """AC-11 ST-4 — no connection is opened to development."""
    for c in (server.migrator, server.runtime):
        async with connect(c) as conn:
            await guard(c, conn)
            for wrong in (replace(c, port=5432), replace(c, host="localhost")):
                with pytest.raises(ValueError, match="port"):
                    await guard(wrong, conn)
    for c, reason in [
        (server.admin, "identity"),
        (replace(server.admin, database="restaurant_test"), "credentials"),
    ]:
        async with connect(c) as conn:
            with pytest.raises(ValueError, match=reason):
                await guard(c, conn)


async def test_dump(database: Database) -> None:
    """AC-8 VO-1 VO-9"""
    data = dump(database.migrator)
    assert data == dump(database.migrator)
    assert b"pg_dump version 18." in data and b"TO app_runtime" in data
    assert b"test_app_" not in data
    assert data == Path("db/schema.sql").read_bytes()


@pytest.mark.parametrize("name", ["postgres", "template1"])
async def test_maintenance(server: Database, name: str) -> None:
    """AC-4 AC-9 C-5 — include default ACLs when no explicit entries exist."""
    async with connect(server.admin) as admin:
        entries = await admin.fetch(
            """
            SELECT grantee=datdba AS owner,privilege_type FROM pg_database,
            LATERAL aclexplode(coalesce(datacl,acldefault('d',datdba)))
            WHERE datname=$1""",
            name,
        )
        assert entries and all(row["owner"] for row in entries)
    for role in (server.runtime, server.migrator):
        with pytest.raises(asyncpg.InsufficientPrivilegeError):
            async with connect(replace(role, database=name)):
                pytest.fail("maintenance database allowed project login")


async def test_setup_password(server: Database) -> None:
    """AC-4 authorisation FR-1 — the last psql probe must require the login secret."""
    wrong = replace(server.runtime, password=server.migrator.password)
    with pytest.raises(RuntimeError, match="password authentication failed"):
        setup(replace(server, runtime=wrong))


async def test_setup_repairs_attributes(server: Database) -> None:
    """AC-4 authorisation FR-2 — temporarily narrow the migrator's rights."""
    try:
        psql(server.admin, "ALTER ROLE test_app_migrator NOCREATEDB")
        setup(server)
        assert (
            psql(
                server.admin,
                "SELECT rolcreatedb FROM pg_roles WHERE rolname='test_app_migrator'",
            )
            == "t"
        )
    finally:
        psql(server.admin, "ALTER ROLE test_app_migrator CREATEDB")
