"""Connection values shared by the processes that start the engine."""

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Connection:
    database: str
    user: str
    password: str = field(repr=False)
    port: int
    host: str = "127.0.0.1"
    size: int = 10
    connect_timeout: float = 5
    wait_timeout: float = 5
    options: dict[str, str] = field(default_factory=dict)


def read(path: Path, *names: str) -> dict[str, str]:
    values = {}
    if path.is_file():
        for line in path.read_text().splitlines():
            key, _, value = line.partition("=")
            if key in names:
                values[key] = value
    for name in names:
        if not values.get(name) or values[name] == "<generated>":
            raise SystemExit(f"Missing {name}")
    return values


@dataclass(frozen=True)
class ServerSettings:
    runtime: Connection

    @classmethod
    def load(cls, root: Path = Path(".")) -> ServerSettings:
        name = "DEV_RUNTIME_PASSWORD"
        return cls(
            Connection(
                "restaurant_dev", "app_runtime", read(root / ".env", name)[name], 5432
            )
        )
