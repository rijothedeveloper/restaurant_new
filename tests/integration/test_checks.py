import json
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path.cwd()
BIN = ROOT / ".venv/bin"


def run(*args: str, cwd: Path = ROOT, fails: bool = False) -> str:
    result = subprocess.run(
        args,
        check=False,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    assert (result.returncode != 0) == fails, result.stdout
    return result.stdout


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """Use the real check recipes and settings without touching the working tree."""
    for name in ("Makefile", "pyproject.toml", ".venv"):
        (tmp_path / name).symlink_to(ROOT / name)
    for name in ("engine", "web", "tests", "frontend"):
        shutil.copytree(
            name,
            tmp_path / name,
            ignore=shutil.ignore_patterns("node_modules", "dist", "__pycache__"),
        )
    (tmp_path / "frontend/node_modules").symlink_to(ROOT / "frontend/node_modules")
    return tmp_path


def test_versions() -> None:
    """AC-2"""
    assert sys.version.split()[0] == Path(".python-version").read_text().strip()
    assert run("node", "-v").strip() == "v" + Path(".node-version").read_text().strip()
    config = tomllib.loads(Path("pyproject.toml").read_text())
    assert config["tool"]["uv"]["required-version"] == "==0.13.15"
    manifest = json.loads(Path("frontend/package.json").read_text())
    assert run("npm", "-v").strip() == manifest["engines"]["npm"]


@pytest.mark.parametrize(
    ("target", "remove"),
    [
        ("unit", "tests/unit"),
        ("unit", "frontend/src/App.test.tsx"),
        ("integration", "tests/integration"),
        ("typecheck", "engine"),
        ("lint", "web"),
        ("build", "frontend/index.html"),
    ],
)
def test_empty_input(project: Path, target: str, remove: str) -> None:
    """AC-3"""
    path = project / remove
    if path.is_dir():
        shutil.rmtree(path)
        path.mkdir()
    else:
        path.unlink()
    run("make", target, cwd=project, fails=True)


@pytest.mark.parametrize(
    ("command", "file", "diagnostic"),
    [
        ("ruff check", "unused.py", "F401"),
        ("ruff format --check", "format.py", "would be reformatted"),
        ("mypy", "strict.py", "[no-untyped-def]"),
        ("mypy", "model.py", "[pydantic-field]"),
    ],
)
def test_python_diagnostics(command: str, file: str, diagnostic: str) -> None:
    """AC-4"""
    tool, *args = command.split()
    assert diagnostic in run(str(BIN / tool), *args, f"fixtures/{file}", fails=True)


def test_template_string() -> None:
    """AC-6"""
    assert (
        tomllib.loads(Path("pyproject.toml").read_text())["tool"]["ruff"][
            "target-version"
        ]
        == "py314"
    )
    run(str(BIN / "ruff"), "check", "fixtures/template.py")
    run(str(BIN / "ruff"), "format", "--check", "fixtures/template.py")


@pytest.mark.parametrize(
    ("file", "script", "diagnostic"),
    [
        ("hook.tsx", "lint", "useHookAtTopLevel"),
        ("alt.tsx", "lint", "useAltText"),
        ("type.ts", "typecheck", "TS2322"),
    ],
)
def test_frontend(project: Path, file: str, script: str, diagnostic: str) -> None:
    """AC-4 AC-7"""
    shutil.copy(Path("fixtures") / file, project / "frontend/src")
    assert diagnostic in run("npm", "run", script, cwd=project / "frontend", fails=True)


DRIVER = "Driver restricted to data access"
COMMANDS = "Web uses commands only"
HTTP = "Engine independent of HTTP"


@pytest.mark.parametrize(
    ("package", "module", "broken"),
    [
        ("web", "asyncpg", DRIVER),  # a
        ("web", "engine.data_access", COMMANDS),  # b
        ("web", "engine.transaction", COMMANDS),  # c
        ("engine", "fastapi", HTTP),  # d
        ("engine", "starlette", HTTP),
        ("engine", "uvicorn", HTTP),
        ("engine", "web", HTTP),  # e
        ("engine", "asyncpg", DRIVER),  # f
        ("web", "engine.commands", None),  # g
        ("engine/data_access", "asyncpg", None),  # h
        ("tests", "asyncpg", None),  # i
        ("web", "engine", COMMANDS),
    ],
)
def test_imports(project: Path, package: str, module: str, broken: str | None) -> None:
    """AC-5"""
    shutil.copy(f"fixtures/imports/{module}.py", project / package / "probe.py")
    output = run("make", "lint", cwd=project, fails=broken is not None)
    assert (f"{broken} BROKEN" if broken else "3 kept, 0 broken") in output


@pytest.mark.parametrize("file", [".env", ".env.tools"])
def test_credentials(file: str) -> None:
    """AC-8"""
    example = file + ".example"
    assert run("git", "check-ignore", "--no-index", file).strip() == file
    assert run("git", "check-ignore", "--no-index", example, fails=True) == ""
    run("git", "ls-files", "--error-unmatch", example)
    assert Path(example).read_text() in {
        "# Application credentials placeholder\n",
        "# Tools credentials placeholder\n",
    }


@pytest.mark.parametrize(
    ("lock", "version"),
    [
        ("uv.lock", "0.168.0"),
        ("frontend/package-lock.json", "19.3.1"),
    ],
)
def test_locked_install(tmp_path: Path, lock: str, version: str) -> None:
    """AC-1 — no install into the active environment, even on regression."""
    for file in (
        "Makefile",
        ".python-version",
        "pyproject.toml",
        "uv.lock",
        "tests/check_locks.py",
        "frontend/package.json",
        "frontend/package-lock.json",
    ):
        target = tmp_path / file
        target.parent.mkdir(exist_ok=True)
        shutil.copy(file, target)
    path = tmp_path / lock
    edited = path.read_text().replace(version, "0.0.0")
    path.write_text(edited)
    uv = ROOT / ".cache/bootstrap/bin/uv"
    output = run(
        "make",
        "install",
        f"UV={uv if uv.exists() else 'uv'}",
        f"UV_CACHE_DIR={tmp_path / 'cache'}",
        "UV_OFFLINE=1",
        cwd=tmp_path,
        fails=True,
    )
    assert f"{lock} disagrees" in output
    assert path.read_text() == edited
    assert not (tmp_path / ".venv").exists()
    assert not (tmp_path / "frontend/node_modules").exists()
