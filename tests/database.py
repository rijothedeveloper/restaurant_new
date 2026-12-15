"""Destructive test operations share one guard and generated scratch names."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import replace
from uuid import uuid4

import asyncpg

from config import Connection
from tools.database import migrate
from tools.settings import Database


@asynccontextmanager
async def connect(c: Connection) -> AsyncIterator[asyncpg.Connection]:
    if (c.host, c.port) != ("127.0.0.1", 5433):
        raise ValueError("test host or port")
    conn = await asyncpg.connect(
        host=c.host,
        port=c.port,
        user=c.user,
        password=c.password,
        database=c.database,
        ssl=False,
        timeout=c.connect_timeout,
        server_settings={"application_name": "helper", **c.options},
    )
    try:
        yield conn
    finally:
        await conn.close(timeout=5)


async def guard(c: Connection, conn: asyncpg.Connection) -> None:
    if (c.host, c.port) != ("127.0.0.1", 5433):
        raise ValueError("test host or port")
    name = await conn.fetchval("SELECT current_database()")
    if name != c.database or not (
        name == "restaurant_test" or name.startswith("restaurant_test_")
    ):
        raise ValueError("test database identity")
    role = await conn.fetchval("SELECT session_user")
    if role != c.user or role not in {"test_app_runtime", "test_app_migrator"}:
        raise ValueError("test credentials")


@asynccontextmanager
async def scratch(db: Database, *, migrated: bool = True) -> AsyncIterator[Database]:
    name = "restaurant_test_" + uuid4().hex
    target = replace(
        db,
        migrator=replace(db.migrator, database=name),
        runtime=replace(db.runtime, database=name),
    )
    async with connect(db.migrator) as control:
        await guard(db.migrator, control)
        await control.execute(f"CREATE DATABASE {name}")
        try:
            await control.execute(
                f"REVOKE ALL ON DATABASE {name} FROM PUBLIC; GRANT CONNECT ON DATABASE {name} TO app_runtime"
            )
            if migrated:
                migrate(target.migrator)
            yield target
        finally:
            await guard(db.migrator, control)
            await control.execute(f"DROP DATABASE {name}")


async def clean(db: Database) -> None:
    async with connect(db.migrator) as conn:
        await guard(db.migrator, conn)
        await conn.execute("SET lock_timeout='2s'")
        tables = await conn.fetchval("""SELECT string_agg(format('%I.%I',schemaname,tablename), ', ' ORDER BY tablename)
            FROM pg_tables WHERE schemaname='public' AND tablename <> 'schema_migrations'""")
        if tables:
            try:
                await conn.execute(f"TRUNCATE {tables} RESTART IDENTITY")
            except asyncpg.LockNotAvailableError:
                # Only a session's own role can see its transaction start.
                query = """SELECT pid,usename,application_name FROM pg_stat_activity
                    WHERE datname=current_database() AND xact_start IS NOT NULL
                    AND pid<>pg_backend_pid() AND usename=current_user"""
                sessions = await conn.fetch(query)
                async with connect(db.runtime) as runtime:
                    sessions.extend(await runtime.fetch(query))
                raise RuntimeError(
                    f"clean-up lock timeout, open transactions {sessions}"
                ) from None
    # The first slice reloads both restaurant fixtures here.
