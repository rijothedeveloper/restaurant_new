import asyncpg
from asyncpg.pool import PoolConnectionProxy

from config import Connection
from engine.commands import DatabaseFault

__all__ = [
    "Errors",
    "Pool",
    "PoolConnectionProxy",
    "begin",
    "commit",
    "fault",
    "is_closed",
    "rollback",
]

Errors = (
    asyncpg.PostgresError,
    asyncpg.InterfaceError,
    asyncpg.InternalClientError,
)


def is_closed(conn: PoolConnectionProxy) -> bool:
    try:
        return conn.is_closed()
    except asyncpg.InterfaceError:
        # A disconnected backend detaches its proxy. Even is_closed then fails.
        return True


def fault(error: Exception, *, closed: bool = False) -> DatabaseFault:
    if isinstance(error, asyncpg.PostgresError):
        code = error.sqlstate
        unavailable = (code is not None and code.startswith("08")) or code in {
            "55P03",
            "57014",
            "25P03",
            "57P01",
            "57P02",
            "57P03",
        }
        return DatabaseFault(
            "unavailable" if unavailable else "defect",
            code,
            error.constraint_name,
            error.table_name,
        )
    if isinstance(error, OSError) or (
        isinstance(error, asyncpg.InterfaceError) and closed
    ):
        return DatabaseFault("unavailable")
    return DatabaseFault("defect")


async def begin(conn: PoolConnectionProxy) -> None:
    await conn.execute("BEGIN")


async def rollback(conn: PoolConnectionProxy) -> None:
    await conn.execute("ROLLBACK")


async def commit(conn: PoolConnectionProxy) -> None:
    # asyncpg.Transaction.commit discards the command tag. PostgreSQL can
    # acknowledge COMMIT with ROLLBACK after a swallowed statement error.
    if await conn.execute("COMMIT") != "COMMIT":
        raise DatabaseFault("defect")


class Pool:
    def __init__(self, c: Connection) -> None:
        self.wait = c.wait_timeout
        self.driver = asyncpg.create_pool(
            host=c.host,
            port=c.port,
            database=c.database,
            user=c.user,
            password=c.password,
            ssl=False,
            min_size=0,
            max_size=c.size,
            timeout=c.connect_timeout,
            server_settings={"application_name": "engine", **c.options},
        )

    async def open(self) -> None:
        await self.driver

    async def acquire(self) -> PoolConnectionProxy:
        return await self.driver.acquire(timeout=self.wait)

    async def release(self, conn: PoolConnectionProxy) -> None:
        await self.driver.release(conn, timeout=5)

    async def close(self) -> None:
        await self.driver.close()
