import asyncio
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from tests.database import scratch
from tests.settings import SuiteSettings
from tools.database import dump, migrate
from tools.settings import Database


def previous(directory: Path) -> None:
    base = os.getenv("MIGRATION_BASE", "main")
    entries = (
        subprocess.check_output(
            ["git", "ls-tree", "--name-only", "-r", base, "--", "db/migrations"]
        )
        .decode()
        .splitlines()
    )
    for entry in entries:
        if entry.endswith(".sql"):
            (directory / Path(entry).name).write_bytes(
                subprocess.check_output(["git", "show", f"{base}:{entry}"])
            )


async def validate(
    db: Database, root: Path = Path("db"), *, write: bool = False
) -> None:
    directory = root / "migrations"
    schema = root / "schema.sql"
    for file in [*directory.rglob("*"), schema]:
        if file.is_file() and b"test_app_" in file.read_bytes():
            raise ValueError(f"test_app_ role in {file}")
    async with scratch(db, migrated=False) as fresh:
        try:
            migrate(fresh.migrator, directory)
        except RuntimeError as exc:
            raise RuntimeError("empty database migration failed") from exc
        data = dump(fresh.migrator)
        if not data.strip():
            raise RuntimeError("empty schema dump")
        if b"test_app_" in data:
            raise ValueError("test_app_ role in fresh schema dump")
        if write:
            schema.write_bytes(data)
            return
        if not schema.exists() or schema.read_bytes() != data:
            raise RuntimeError("schema dump differs")
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        previous(base)
        async with scratch(db, migrated=False) as upgrade:
            try:
                if list(base.glob("*.sql")):
                    migrate(upgrade.migrator, base)
                # First slice loads prior fixtures here and checks integrity after upgrade.
                migrate(upgrade.migrator, directory)
                for file in base.glob("*.sql"):
                    if (
                        not (directory / file.name).exists()
                        or file.read_bytes() != (directory / file.name).read_bytes()
                    ):
                        raise RuntimeError("base migration changed")
            except RuntimeError as exc:
                raise RuntimeError("previous schema migration failed") from exc


if __name__ == "__main__":
    asyncio.run(
        validate(SuiteSettings.load().database, write=sys.argv[1:] == ["write"])
    )
