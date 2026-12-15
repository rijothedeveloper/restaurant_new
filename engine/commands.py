from typing import Literal as _Literal


class DatabaseFault(Exception):
    """The only database error information adapters may receive."""

    def __init__(
        self,
        kind: _Literal["unavailable", "defect"],
        sqlstate: str | None = None,
        constraint: str | None = None,
        table: str | None = None,
    ) -> None:
        super().__init__(kind)
        self.kind = kind
        self.sqlstate = sqlstate
        self.constraint = constraint
        self.table = table
