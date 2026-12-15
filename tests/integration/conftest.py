from collections.abc import AsyncIterator

import pytest
import pytest_asyncio

from engine.data_access.pool import Pool
from tests.database import clean, scratch
from tests.settings import SuiteSettings
from tools.settings import Database


@pytest.fixture(scope="session")
def server() -> Database:
    return SuiteSettings.load().database


@pytest_asyncio.fixture(scope="session")
async def run_database(server: Database) -> AsyncIterator[Database]:
    async with scratch(server) as db:
        yield db


@pytest_asyncio.fixture
async def database(run_database: Database) -> Database:
    await clean(run_database)
    return run_database


@pytest_asyncio.fixture
async def sandbox(database: Database) -> AsyncIterator[Database]:
    async with scratch(database) as db:
        yield db


@pytest_asyncio.fixture
async def pool(database: Database) -> AsyncIterator[Pool]:
    instance = Pool(database.runtime)
    await instance.open()
    try:
        yield instance
    finally:
        await instance.close()
