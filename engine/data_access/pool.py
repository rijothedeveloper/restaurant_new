import asyncpg
from asyncpg.pool import PoolConnectionProxy

from config import Connection
from engine.commands import DatabaseFault

__all__ = ["Errors", "Pool", "PoolConnectionProxy", "fault"]

Errors = (
    asyncpg.PostgresError,
    asyncpg.InterfaceError,
    asyncpg.InternalClientError,
    OSError,
)


def fault(error: Exception) -> DatabaseFault:
    if isinstance(error, asyncpg.PostgresError):
        code = error.sqlstate
        unavailable = code.startswith("08") or code in {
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
        isinstance(error, asyncpg.InterfaceError) and "closed" in str(error)
    ):
        return DatabaseFault("unavailable")
    return DatabaseFault("defect")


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
