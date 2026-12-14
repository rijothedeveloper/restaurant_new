from engine import commands


def test_empty_interface() -> None:
    """AC-3 — importing the skeleton exposes no commands."""
    assert not [name for name in vars(commands) if not name.startswith("_")]
