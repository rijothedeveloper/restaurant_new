import asyncio
from collections.abc import AsyncIterator, Iterator
from contextlib import asynccontextmanager, contextmanager
from typing import Never

from engine.commands import DatabaseFault
from engine.data_access import pool as driver
from engine.data_access.pool import Errors, Pool, PoolConnectionProxy, fault, is_closed


def _raise_safe(safe: DatabaseFault) -> Never:
    # Suppressing display alone leaves the driver's original row in __context__.
    try:
        raise safe from None
    finally:
        safe.__context__ = None


@contextmanager
def _driver(conn: PoolConnectionProxy | None = None) -> Iterator[None]:
    try:
        yield
    except (*Errors, OSError) as exc:
        _raise_safe(fault(exc, closed=conn is not None and is_closed(conn)))


@asynccontextmanager
async def transaction(pool: Pool) -> AsyncIterator[PoolConnectionProxy]:
    with _driver():
        conn = await pool.acquire()
    try:
        with _driver(conn):
            await driver.begin(conn)
        try:
            yield conn
        except BaseException as exc:
            # Capture the state before a failed rollback can close the connection.
            closed = is_closed(conn)
            try:
                await driver.rollback(conn)
            except (*Errors, OSError, asyncio.CancelledError):
                if not is_closed(conn):
                    conn.terminate()
            if isinstance(exc, Errors):
                _raise_safe(fault(exc, closed=closed))
            raise
        with _driver(conn):
            await driver.commit(conn)
    finally:
        with _driver():
            await pool.release(conn)
