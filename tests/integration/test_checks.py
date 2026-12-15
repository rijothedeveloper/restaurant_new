import json
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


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
    shutil.copy(ROOT / "compose.yaml", tmp_path)
    for name in ("Makefile", "pyproject.toml", ".venv"):
        (tmp_path / name).symlink_to(ROOT / name)
    for name in ("engine", "web", "tests", "frontend", "tools", "config"):
        shutil.copytree(
            ROOT / name,
            tmp_path / name,
            ignore=shutil.ignore_patterns("node_modules", "dist", "__pycache__"),
        )
    (tmp_path / "frontend/node_modules").symlink_to(ROOT / "frontend/node_modules")
    return tmp_path


def test_versions() -> None:
    """AC-2"""
    assert sys.version.split()[0] == (ROOT / ".python-version").read_text().strip()
    assert (
        run("node", "-v").strip() == "v" + (ROOT / ".node-version").read_text().strip()
    )
    config = tomllib.loads((ROOT / "pyproject.toml").read_text())
    assert config["tool"]["uv"]["required-version"] == "==0.13.15"
    manifest = json.loads((ROOT / "frontend/package.json").read_text())
    assert run("npm", "-v").strip() == manifest["engines"]["npm"]


@pytest.mark.parametrize(
    ("target", "remove"),
    [
        ("unit", "tests/unit"),
        ("unit", "frontend/src/App.test.tsx"),
        ("integration", "tests/integration"),
        ("typecheck", "engine"),
        ("lint", "web"),
        ("lint", "frontend/src"),
        ("typecheck", "frontend/src"),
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
    ("target", "file", "diagnostic"),
    [
        ("lint", "unused.py", "F401"),
        ("lint", "format.py", "would be reformatted"),
        ("typecheck", "strict.py", "[no-untyped-def]"),
        ("typecheck", "model.py", "[pydantic-field]"),
        ("lint", "hook.tsx", "useHookAtTopLevel"),
        ("lint", "alt.tsx", "useAltText"),
        ("lint", "warning.ts", "noUnusedVariables"),
        ("typecheck", "type.ts", "TS2322"),
    ],
)
def test_diagnostics(project: Path, target: str, file: str, diagnostic: str) -> None:
    """AC-4 AC-7 — require the recorded command to report this fixture."""
    destination = "engine" if file.endswith(".py") else "frontend/src"
    shutil.copy(ROOT / "fixtures" / file, project / destination)
    output = run("make", target, cwd=project, fails=True)
    assert file in output and diagnostic in output, output


def test_template_string(project: Path) -> None:
    """AC-6"""
    assert (
        tomllib.loads((ROOT / "pyproject.toml").read_text())["tool"]["ruff"][
            "target-version"
        ]
        == "py314"
    )
    shutil.copy(ROOT / "fixtures/template.py", project / "engine")
    run("make", "lint", cwd=project)


@pytest.mark.parametrize("root", ["engine", "web", "tests"])
@pytest.mark.parametrize("nested", [False, True])
def test_missing_package_marker(project: Path, root: str, nested: bool) -> None:
    """AC-5 CR-2 — Import Linter skips implicit namespace packages."""
    directory = project / root / "missing"
    if nested:
        directory /= "child"
    shutil.copytree(ROOT / "fixtures/namespace", directory)
    if nested:
        (directory / "__init__.py").touch()
    output = run("make", "lint", cwd=project, fails=True)
    assert "implicit-namespace-package" in output and "missing" in output, output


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
        # TASK-002 AC-6
        *[
            (source, module, "Privileged settings stay outside the application")
            for source in ("web", "engine")
            for module in ("tools.settings", "tests.settings")
        ],
    ],
)
def test_imports(project: Path, package: str, module: str, broken: str | None) -> None:
    """AC-5"""
    shutil.copy(ROOT / f"fixtures/imports/{module}.py", project / package / "probe.py")
    output = run("make", "lint", cwd=project, fails=broken is not None)
    assert (f"{broken} BROKEN" if broken else "4 kept, 0 broken") in output


@pytest.mark.parametrize("file", [".env", ".env.tools"])
def test_credentials(file: str) -> None:
    """AC-8"""
    example = file + ".example"
    assert run("git", "check-ignore", "--no-index", file).strip() == file
    assert run("git", "check-ignore", "--no-index", example, fails=True) == ""
    run("git", "ls-files", "--error-unmatch", example)
    lines = (ROOT / example).read_text().splitlines()
    assert lines and all(
        line.endswith("=<generated>") and line.split("=")[0].endswith("_PASSWORD")
        for line in lines
    )


@pytest.fixture
def install_project(tmp_path: Path) -> Path:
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
        shutil.copy(ROOT / file, target)
    return tmp_path


def failed_install(project: Path) -> str:
    return run(
        "make",
        "install",
        f"UV_CACHE_DIR={project / 'cache'}",
        "UV_OFFLINE=1",
        "npm_config_offline=true",
        cwd=project,
        fails=True,
    )


@pytest.mark.parametrize(
    ("lock", "version"),
    [
        ("uv.lock", "0.168.0"),
        ("frontend/package-lock.json", "19.3.1"),
    ],
)
def test_locked_install(install_project: Path, lock: str, version: str) -> None:
    """AC-1 — the preflight rejects direct dependency edits."""
    path = install_project / lock
    edited = path.read_text().replace(version, "0.0.0", 1)
    path.write_text(edited)
    output = failed_install(install_project)
    assert f"{lock} disagrees" in output
    assert path.read_text() == edited
    assert not (install_project / ".venv").exists()
    assert not (install_project / "frontend/node_modules").exists()


def test_transitive_lock_edit(install_project: Path) -> None:
    """AC-1 — uv itself must reject a version inconsistent with its wheel."""
    path = install_project / "uv.lock"
    original = path.read_text()
    edited = original.replace(
        'name = "starlette"\nversion = "1.10.0"',
        'name = "starlette"\nversion = "1.9.0"',
        1,
    )
    assert edited != original
    path.write_text(edited)
    output = failed_install(install_project)
    assert "Failed to parse `uv.lock`" in output, output
    assert "starlette" in output and "inconsistent version" in output, output
    assert path.read_text() == edited
    assert not list((install_project / ".venv").rglob("*.dist-info"))
    assert not (install_project / "frontend/node_modules").exists()


def test_locked_recipes() -> None:
    """AC-1 CR-3 — check the real installer invocations beyond the preflight."""
    assert run("make", "--no-print-directory", "-n", "install").splitlines() == [
        "uv run --no-project python tests/check_locks.py",
        "uv sync --locked",
        "cd frontend && npm ci",
        ".venv/bin/python -m tools.dbmate",
    ]


@pytest.mark.parametrize(
    "replacement",
    [
        'ports: ["5432:5432"]',
        'ports: ["0.0.0.0:5432:5432"]',
        'ports: [{target: 5432, published: "5432"}]',
        "network_mode: host",
    ],
)
def test_unsafe_compose(project: Path, replacement: str) -> None:
    """TASK-002 AC-2"""
    path = project / "compose.yaml"
    path.write_text(
        path.read_text().replace('ports: ["127.0.0.1:5432:5432"]', replacement)
    )
    assert "Unsafe Compose" in run("make", "lint", cwd=project, fails=True)
