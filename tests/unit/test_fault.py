import asyncpg
import pytest

from engine.data_access.pool import fault


@pytest.mark.parametrize(
    ("code", "kind"),
    [
        ("42501", "defect"),
        ("23505", "defect"),
        ("40P01", "defect"),
        ("08006", "unavailable"),
        ("55P03", "unavailable"),
        ("57014", "unavailable"),
        ("25P03", "unavailable"),
    ],
)
def test_safe_fault(code: str, kind: str) -> None:
    """AC-14"""
    marker = "synthetic-marker"
    error = asyncpg.PostgresError.new(
        {
            "C": code,
            "M": marker,
            "D": marker,
            "H": marker,
            "n": "unique_sample",
            "t": "sample",
        },
        query=marker,
    )
    safe = fault(error)
    assert (safe.kind, safe.sqlstate, safe.constraint, safe.table) == (
        kind,
        code,
        "unique_sample",
        "sample",
    )
    assert marker not in repr((safe, vars(safe), str(safe)))
    assert safe.__context__ is safe.__cause__ is None
