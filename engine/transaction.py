import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from engine.data_access.pool import Errors, Pool, PoolConnectionProxy, fault


@asynccontextmanager
async def transaction(pool: Pool) -> AsyncIterator[PoolConnectionProxy]:
    try:
        conn = await pool.acquire()
        try:
            tx = conn.transaction()
            await tx.start()
            try:
                yield conn
            except BaseException:
                try:
                    await tx.rollback()
                except (*Errors, asyncio.CancelledError):
                    if not conn.is_closed():
                        conn.terminate()
                raise
            else:
                await tx.commit()
        finally:
            await pool.release(conn)
    except Errors as exc:
        safe = fault(exc)
    else:
        return
    # asynccontextmanager resumes inside the caller's exception handler.
    # Suppressing display alone would leave the original row in __context__.
    try:
        raise safe from None
    finally:
        safe.__context__ = None
