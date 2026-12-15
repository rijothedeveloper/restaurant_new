import secrets
import shutil
import stat
import subprocess
from dataclasses import asdict
from pathlib import Path

import pytest

from config import ServerSettings
from tests.settings import SuiteSettings
from tools.settings import ToolsSettings


def passwords(root: Path) -> dict[str, str]:
    return dict(
        line.split("=", 1)
        for file in (".env", ".env.tools")
        for line in (root / file).read_text().splitlines()
    )


@pytest.fixture
def generated(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    for path in ["Makefile", ".venv", "tools", "config"]:
        (tmp_path / path).symlink_to(Path(path).resolve())
    for path in [".env.example", ".env.tools.example"]:
        shutil.copy(path, tmp_path)
    subprocess.run(["make", "credentials"], cwd=tmp_path, check=True)
    return tmp_path


def test_credentials(generated: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC-6 AC-7 ST-13 ST-15"""
    values = passwords(generated)
    assert len(set(values.values())) == len(values) == 6
    assert all(len(v) == 64 for v in values.values())
    for name, value in values.items():
        monkeypatch.setenv(name, value)
    for name in [".env", ".env.tools"]:
        assert stat.S_IMODE((generated / name).stat().st_mode) == 0o600
    assert subprocess.run(
        ["make", "credentials"], cwd=generated, check=False
    ).returncode
    assert passwords(generated) == values
    tools = ToolsSettings.load(generated)
    server = ServerSettings.load(generated)
    assert server.runtime == tools.dev.runtime
    assert server.runtime.user == "app_runtime"
    assert server.runtime.password == values["DEV_RUNTIME_PASSWORD"]
    assert all(
        v not in str(asdict(server))
        for k, v in values.items()
        if k != "DEV_RUNTIME_PASSWORD"
    )
    (generated / ".env").unlink()
    assert SuiteSettings.load(generated).database == tools.test
    assert subprocess.run(
        ["make", "credentials"], cwd=generated, check=False
    ).returncode
    assert not (generated / ".env").exists()


@pytest.mark.parametrize(
    ("file", "name", "settings"),
    [
        (".env", "DEV_RUNTIME_PASSWORD", ServerSettings),
        (".env.tools", "DEV_MIGRATOR_PASSWORD", ToolsSettings),
        (".env.tools", "TEST_RUNTIME_PASSWORD", SuiteSettings),
    ],
)
def test_missing(
    generated: Path,
    file: str,
    name: str,
    settings: type[ServerSettings | ToolsSettings | SuiteSettings],
) -> None:
    """AC-7 ST-15"""
    path = generated / file
    path.write_text(
        "\n".join(
            line
            for line in path.read_text().splitlines()
            if not line.startswith(name + "=")
        )
    )
    with pytest.raises(SystemExit) as error:
        settings.load(generated)
    assert str(error.value) == f"Missing {name}"


def test_no_tracked_passwords() -> None:
    """AC-7 ST-15. Report only the path, even when a value is found."""
    for file in [".env", ".env.tools"]:
        subprocess.run(["git", "check-ignore", "-q", file], check=True)
    values = passwords(Path(".")).values()
    for name in subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0"):
        if name and Path(name).is_file():
            content = Path(name).read_bytes()
            if any(value.encode() in content for value in values):
                pytest.fail(f"Credential in {name}")


def test_ci_credentials(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC-20 — service password only, fresh local role passwords."""
    from tools.settings import credentials

    for name in [".env.example", ".env.tools.example"]:
        shutil.copy(name, tmp_path)
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.delenv("POSTGRES_PASSWORD", raising=False)
    with pytest.raises(SystemExit, match="Missing POSTGRES_PASSWORD"):
        credentials(tmp_path)

    value = secrets.token_hex(16)
    monkeypatch.setenv("POSTGRES_PASSWORD", value)
    credentials(tmp_path)
    values = passwords(tmp_path)
    assert values.pop("TEST_POSTGRES_PASSWORD") == value
    assert value not in values.values() and len(set(values.values())) == 5
