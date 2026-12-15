import os
import secrets
from dataclasses import dataclass, field
from pathlib import Path

from config import Connection, ServerSettings, read


def credentials(root: Path = Path(".")) -> None:
    files = [root / ".env", root / ".env.tools"]
    if any(os.path.lexists(p) for p in files):
        raise SystemExit("Credential file already exists")
    run_password = os.getenv("POSTGRES_PASSWORD")
    ci = os.getenv("GITHUB_ACTIONS") == "true"
    if ci and not run_password:
        raise SystemExit("Missing POSTGRES_PASSWORD")
    used = set()
    for path in files:
        lines = []
        for line in Path(f"{path}.example").read_text().splitlines():
            name, _, placeholder = line.partition("=")
            if placeholder != "<generated>":
                raise SystemExit("Expected credential placeholder")
            password = secrets.token_hex(32)
            if name == "TEST_POSTGRES_PASSWORD" and ci and run_password:
                password = run_password
            if not password or password in used:
                raise SystemExit("Expected distinct credentials")
            used.add(password)
            lines.append(f"{name}={password}\n")
        with os.fdopen(
            os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w"
        ) as f:
            f.writelines(lines)


@dataclass(frozen=True)
class Database:
    admin: Connection
    migrator: Connection
    runtime: Connection
    timeouts: dict[str, str] = field(
        default_factory=lambda: {
            "lock_timeout": "5s",
            "statement_timeout": "10s",
            "idle_in_transaction_session_timeout": "15s",
        }
    )


TEST_KEYS = (
    "TEST_POSTGRES_PASSWORD",
    "TEST_MIGRATOR_PASSWORD",
    "TEST_RUNTIME_PASSWORD",
)


def test_database(root: Path) -> Database:
    return _test_connections(read(root / ".env.tools", *TEST_KEYS))


def _test_connections(values: dict[str, str]) -> Database:
    return Database(
        Connection("postgres", "postgres", values["TEST_POSTGRES_PASSWORD"], 5433),
        Connection(
            "restaurant_test",
            "test_app_migrator",
            values["TEST_MIGRATOR_PASSWORD"],
            5433,
        ),
        Connection(
            "restaurant_test", "test_app_runtime", values["TEST_RUNTIME_PASSWORD"], 5433
        ),
    )


@dataclass(frozen=True)
class ToolsSettings:
    dev: Database
    test: Database

    @classmethod
    def load(cls, root: Path = Path(".")) -> ToolsSettings:
        values = read(
            root / ".env.tools",
            "DEV_POSTGRES_PASSWORD",
            "DEV_MIGRATOR_PASSWORD",
            *TEST_KEYS,
        )
        return cls(
            Database(
                Connection(
                    "postgres", "postgres", values["DEV_POSTGRES_PASSWORD"], 5432
                ),
                Connection(
                    "restaurant_dev",
                    "app_migrator",
                    values["DEV_MIGRATOR_PASSWORD"],
                    5432,
                ),
                ServerSettings.load(root).runtime,
            ),
            _test_connections(values),
        )


if __name__ == "__main__":
    credentials()
