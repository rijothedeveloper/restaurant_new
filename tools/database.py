"""Fixed server setup and container-local PostgreSQL clients."""

import os
import re
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

from config import Connection
from tools.dbmate import BIN
from tools.settings import Database, ToolsSettings, test_database


def diagnostic(stderr: bytes, *passwords: str) -> str:
    message = stderr.decode(errors="replace").strip()
    message = re.sub(r"(?i)postgres(?:ql)?://\S+", "[redacted URL]", message)
    for password in passwords:
        if password:
            message = message.replace(quote(password, safe=""), "[redacted]").replace(
                password, "[redacted]"
            )
    return message


def client(c: Connection, *args: str, sql: str = "") -> bytes:
    container = os.getenv("TEST_CONTAINER") if c.port == 5433 else None
    if container:
        docker = ["docker", "exec", "-i", container]
    else:
        docker = [
            "docker",
            "compose",
            "--env-file",
            ".env.tools",
            "exec",
            "-T",
            "test" if c.port == 5433 else "dev",
        ]
    # The container's hostname resolves to its network interface, where the
    # image requires SCRAM. Loopback and local sockets would trust any password.
    # Pass credentials on stdin, never as docker arguments.
    result = subprocess.run(
        [
            *docker,
            "sh",
            "-ec",
            'IFS= read -r PGPASSWORD; export PGPASSWORD; exec "$@" -h "$(hostname)"',
            "sh",
            args[0],
            "-U",
            c.user,
            "-d",
            c.database,
            *args[1:],
        ],
        input=(c.password + "\n" + sql + "\n").encode(),
        capture_output=True,
        check=False,
        timeout=30,
    )
    if result.returncode:
        # The two lines after each psql password prompt are secrets too.
        lines = sql.splitlines()
        secrets = [
            lines[i + 1]
            for i, line in enumerate(lines[:-1])
            if line.startswith("\\password ")
        ]
        detail = diagnostic(result.stderr, c.password, *secrets)
        raise RuntimeError(f"{args[0]} failed for {c.database} as {c.user}: {detail}")
    return result.stdout


def psql(c: Connection, sql: str) -> str:
    return client(c, "psql", "-XqAt", "-v", "ON_ERROR_STOP=1", sql=sql).decode().strip()


def setup(db: Database) -> None:
    admin = db.admin
    test = admin.port == 5433
    if not test and os.getenv("GITHUB_ACTIONS") == "true":
        raise SystemExit("CI cannot set up development")
    for attempt in range(30):
        try:
            psql(admin, "SELECT 1;")
            break
        except RuntimeError:
            if attempt == 29:
                raise
            time.sleep(1)
    if (
        os.getenv("TEST_CONTAINER")
        and test
        and psql(admin, "SHOW log_error_verbosity;") != "terse"
    ):
        psql(
            admin,
            "ALTER SYSTEM SET log_error_verbosity = 'terse';\nSELECT pg_reload_conf();",
        )
    owner, runtime, name = (
        ("test_app_migrator", "test_app_runtime", "restaurant_test")
        if test
        else ("app_migrator", "app_runtime", "restaurant_dev")
    )
    roles = set(psql(admin, "SELECT rolname FROM pg_roles;").splitlines())
    if test and "app_runtime" not in roles:
        psql(admin, "CREATE ROLE app_runtime NOLOGIN;")
    for role, credential in [(owner, db.migrator), (runtime, db.runtime)]:
        create = "CREATEDB" if test and role == owner else "NOCREATEDB"
        if role not in roles:
            # psql's password command sends a verifier instead of the clear text.
            psql(
                admin,
                f"BEGIN;\nCREATE ROLE {role} LOGIN {create};\n\\password {role}\n{credential.password}\n{credential.password}\nCOMMIT;",
            )
        psql(
            admin,
            f"ALTER ROLE {role} LOGIN NOSUPERUSER NOCREATEROLE "
            f"{create} "
            "NOREPLICATION NOBYPASSRLS INHERIT;",
        )
    if test:
        psql(
            admin,
            "ALTER ROLE app_runtime NOLOGIN PASSWORD NULL NOSUPERUSER "
            "NOCREATEROLE NOCREATEDB NOREPLICATION NOBYPASSRLS INHERIT;",
        )
        psql(
            admin,
            "GRANT app_runtime TO test_app_runtime WITH INHERIT TRUE, SET FALSE, ADMIN FALSE;",
        )
    psql(admin, "REVOKE ALL ON DATABASE postgres, template1 FROM PUBLIC;")
    for key, value in db.timeouts.items():
        psql(admin, f"ALTER ROLE {runtime} SET {key} = '{value}';")
    if name not in psql(admin, "SELECT datname FROM pg_database;").splitlines():
        psql(admin, f"CREATE DATABASE {name} OWNER {owner};")
    psql(
        db.migrator,
        f"REVOKE ALL ON DATABASE {name} FROM PUBLIC; GRANT CONNECT ON DATABASE {name} TO app_runtime;",
    )
    psql(db.runtime, "SELECT 1;")


def migrate(c: Connection, directory: Path = Path("db/migrations")) -> None:
    if c.user not in {"app_migrator", "test_app_migrator"}:
        raise ValueError("Expected migrator")
    url = f"postgres://{c.user}:{quote(c.password, safe='')}@{c.host}:{c.port}/{c.database}?sslmode=disable"
    result = subprocess.run(
        [
            str(BIN),
            "--env",
            "MIGRATION_URL",
            "--env-file",
            os.devnull,
            "--no-dump-schema",
            "--migrations-dir",
            str(directory),
            "migrate",
            "--strict",
        ],
        env={"MIGRATION_URL": url},
        capture_output=True,
        check=False,
        timeout=60,
    )
    if result.returncode:
        detail = diagnostic(result.stderr, c.password)
        raise RuntimeError(f"dbmate failed on {c.database}: {detail}")


def dump(c: Connection) -> bytes:
    data = client(
        c, "pg_dump", "--schema-only", "--no-owner", "--restrict-key=RestaurantSchema18"
    )
    if not data.strip():
        raise RuntimeError("empty schema dump")
    return data.rstrip() + b"\n"


if __name__ == "__main__":
    operation, server = sys.argv[1:]
    if server not in {"test", "dev", "both"}:
        raise SystemExit("unknown server")
    if server == "test":
        databases = [test_database(Path("."))]
    else:
        tools = ToolsSettings.load()
        databases = [tools.dev] if server == "dev" else [tools.dev, tools.test]
    for database in databases:
        if operation == "setup":
            setup(database)
        elif operation == "migrate":
            migrate(database.migrator)
        else:
            raise SystemExit("unknown operation")
