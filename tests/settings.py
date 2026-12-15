from dataclasses import dataclass
from pathlib import Path

from tools.settings import Database, test_database


@dataclass(frozen=True)
class SuiteSettings:
    database: Database

    @classmethod
    def load(cls, root: Path = Path(".")) -> SuiteSettings:
        return cls(test_database(root))
