import re
from pathlib import Path

import pytest

from tools.compose import image

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github/workflows/ci.yml"
COMMANDS = (ROOT / "AGENTS.md").read_text().split("## Commands\n")[1]


def sections(text: str, indent: int) -> dict[str, str]:
    """Split the workflow's block mappings, rejecting duplicates and unknown syntax."""
    blocks: dict[str, str] = {}
    key = ""
    for line in text.splitlines():
        if not line.strip():
            continue
        if line.startswith(" " * (indent + 2)):
            assert key, "unexpected indentation"
            blocks[key] += "\n" + line
        else:
            assert line.startswith(" " * indent), "invalid indentation"
            key, separator, value = line[indent:].partition(":")
            assert separator and re.fullmatch(r"[a-z_-]+", key), "invalid key"
            assert key not in blocks, "duplicate key"
            blocks[key] = value.strip()
    return blocks


PASSWORD = "POSTGRES_PASSWORD: ${{ github.run_id }}-${{ github.run_attempt }}"
CONTAINER = "          TEST_CONTAINER: ${{ job.services.postgres.id }}"
BASE = "          MIGRATION_BASE: ${{ github.event.pull_request.base.sha || github.event.before || github.sha }}"


def check_workflow(text: str) -> None:
    """AC-9 to AC-16. Check each policy before the step allow-list."""
    assert not re.search(r"(?i)\bsecrets\b", text), "secrets"
    assert "pull_request_target" not in text, "target"
    assert not re.search(
        r"(?i)(password[a-z0-9_]*|passwd|database_url|connection_string|dsn)\s*[:=]"
        r"|[a-z][a-z0-9+.\-]*://[^:/@\s]+:[^/@\s]+@[^/\s]+",
        "\n".join(line for line in text.splitlines() if line.strip() != PASSWORD),
    ), "credentials"
    assert len(re.findall(r"(?m)^ +services:", text)) == 1, "services"
    workflow = sections(text, 0)
    assert workflow.keys() == {"name", "on", "permissions", "concurrency", "jobs"}, (
        "workflow"
    )
    assert workflow["name"] == "CI", "workflow"
    triggers = sections(workflow["on"], 2)
    assert triggers == {
        "pull_request": "\n    branches: [main]",
        "push": "\n    branches: [main]",
        "workflow_dispatch": "",
    }, "triggers"
    assert sections(workflow["permissions"], 2) == {"contents": "read"}, "permissions"
    concurrency = sections(workflow["concurrency"], 2)
    assert (
        concurrency.get("group")
        == "ci-${{ github.event_name }}-${{ github.event.pull_request.number || github.run_id }}"
    ), "group"
    assert (
        concurrency.get("cancel-in-progress")
        == "${{ github.event_name == 'pull_request' }}"
    ), "cancellation"
    assert len(concurrency) == 2, "concurrency"
    jobs = sections(workflow["jobs"], 2)
    assert list(jobs) == ["checks"], "jobs"
    job = sections(jobs["checks"], 4)
    assert "permissions" not in job, "permissions"
    assert job.get("name") == "checks", "job-name"
    assert job.get("runs-on") in {"ubuntu-22.04", "ubuntu-24.04", "ubuntu-latest"}, (
        "runner"
    )
    timeout = job.get("timeout-minutes", "")
    assert timeout.isdecimal() and 1 <= int(timeout) <= 15, "timeout"
    services = sections(job["services"], 6)
    assert list(services) == ["postgres"], "services"
    postgres = sections(services["postgres"], 8)
    assert postgres.keys() == {"image", "ports", "env"}, "services"
    assert postgres["image"] == image(), "image"
    assert postgres["ports"] == '\n          - "127.0.0.1:5433:5432"', "ports"
    assert postgres["env"] == "\n          " + PASSWORD, "credentials"
    assert job.keys() == {"name", "runs-on", "timeout-minutes", "services", "steps"}, (
        "job keys"
    )
    check_steps(job["steps"])


def check_steps(text: str) -> None:
    first, *steps = text.split("\n      - ")
    assert not first and len(steps) == 14, "steps"
    for action in re.findall(r"(?m)^ +(?:- )?uses: (.*)$", text):
        assert action.startswith(("actions/", "astral-sh/")), "publisher"
        assert re.fullmatch(r"[\w/-]+@[0-9a-f]{40} # v\d+\.\d+\.\d+", action), "pin"

    checkout, uv, python, node, *checks = steps
    for step, name in [
        (checkout, "actions/checkout"),
        (uv, "astral-sh/setup-uv"),
        (node, "actions/setup-node"),
    ]:
        assert step.startswith(f"uses: {name}@"), "setup"
    assert checkout.splitlines()[1:] == [
        "        with:",
        "          persist-credentials: false",
        "          fetch-depth: 0",
    ], "checkout"
    assert python == "name: Install Python\n        run: uv python install", "python"
    assert uv.splitlines()[1:] == [
        "        with:",
        '          version: "0.13.15"',
        "          enable-cache: true",
        "          cache-dependency-glob: uv.lock",
    ], "uv-cache"
    assert node.splitlines()[1:] == [
        "        with:",
        "          node-version-file: .node-version",
        "          cache: npm",
        "          cache-dependency-path: frontend/package-lock.json",
    ], "npm-cache"
    commands = dict(
        re.findall(r"^\| ([^|]+) \| `(make \w+)` \|$", COMMANDS, re.MULTILINE)
    )
    names = [
        "Install dependencies",
        "Generate credentials once",
        "Set up test roles",
        "Apply test migrations",
        "Validate database migrations",
        "Lint",
        "Type check",
        "Unit tests",
        "Integration tests",
        "Build the screens",
    ]
    for name, step in zip(names, checks, strict=True):
        title, *conditions, command = step.splitlines()
        assert (
            title == f"name: {name}" and command == f"        run: {commands[name]}"
        ), "commands"
        expected = [] if name in names[:4] else ["        if: ${{ !cancelled() }}"]
        if name == "Generate credentials once":
            expected.extend(["        env:", "          " + PASSWORD])
        if name == "Set up test roles":
            expected.extend(["        env:", CONTAINER])
        if name in {"Validate database migrations", "Integration tests"}:
            expected.extend(["        env:", CONTAINER, BASE])
        assert conditions == expected, "continuation"


def test_workflow() -> None:
    """AC-9 AC-10 AC-12 AC-14 AC-15 AC-16 and local parts of AC-11 AC-13"""
    check_workflow(WORKFLOW.read_text())


@pytest.mark.parametrize("minutes", [1, 10, 15])
def test_valid_timeout(minutes: int) -> None:
    """AC-9 permits a shorter job."""
    check_workflow(
        re.sub(
            r"timeout-minutes: [0-9]+",
            f"timeout-minutes: {minutes}",
            WORKFLOW.read_text(),
        )
    )


@pytest.mark.parametrize(
    ("rule", "before", "after"),
    [
        ("target", "pull_request:", "pull_request_target:"),
        ("triggers", "push:", "schedule:"),
        ("triggers", "branches: [main]", "branches: [dev]"),
        ("triggers", "workflow_dispatch:", "workflow_dispatch:\n  release:"),
        ("triggers", "  push:", "    paths: ['*.py']\n  push:"),
        ("permissions", "contents: read", "contents: write"),
        (
            "permissions",
            "    name: checks",
            "    permissions: write-all\n    name: checks",
        ),
        ("jobs", "  checks:", "  other:"),
        ("job-name", "name: checks", "name: different"),
        ("runner", "runs-on:", "runs-on: self-hosted"),
        ("runner", "runs-on:", "runs-on: ubuntu-latest-16-cores"),
        ("timeout", "timeout-minutes:", "timeout-minutes: 16"),
        ("timeout", "timeout-minutes:", "timeout-minutes: 0"),
        ("timeout", "timeout-minutes:", ""),
        ("publisher", "actions/checkout@", "third-party/checkout@"),
        ("pin", "setup-node@", "setup-node@v6 # "),
        ("group", "group: ci-", "group: fixed # "),
        ("group", "pull_request.number", "run_id"),
        ("cancellation", "cancel-in-progress:", "other:"),
        ("cancellation", "== 'pull_request'", "!= 'pull_request'"),
        ("uv-cache", "uv.lock", "pyproject.toml"),
        ("npm-cache", "frontend/package-lock.json", "frontend/package.json"),
        ("commands", "make lint", "make format"),
        ("continuation", "!cancelled()", "success()"),
        ("credentials", "    steps:", "    env: {PASSWORD: dummy}\n    steps:"),
        ("credentials", "    steps:", "    env: {DATABASE_URL: dummy}\n    steps:"),
        ("secrets", "make build", "echo ${{ secrets.VALUE }}"),
        ("secrets", "make build", "echo ${{ secrets['VALUE'] }}"),
        ("credentials", "make integration", "DB=postgres://u:p@h/db make integration"),
        ("steps", "make build", "make build\n      - run: deploy"),
        ("credentials", PASSWORD, "POSTGRES_PASSWORD: dummy"),
        ("credentials", PASSWORD, PASSWORD + "extra"),
        (
            "credentials",
            "make integration",
            "DB=postgres://$USER:$PASS@h/db make integration",
        ),
        ("services", "      postgres:", "      extra: {}\n      postgres:"),
        ("image", "image: postgres:", "image: other:"),
        ("ports", "127.0.0.1:5433", "0.0.0.0:5433"),
        ("services", "    steps:", "    services: {db: {image: postgres}}\n    steps:"),
    ],
)
def test_reject_mutation(rule: str, before: str, after: str) -> None:
    """AC-16"""
    original = WORKFLOW.read_text()
    if rule in {"timeout", "runner"}:
        before = next(
            line.strip()
            for line in original.splitlines()
            if line.strip().startswith(before)
        )
    assert before in original
    with pytest.raises(AssertionError, match=rf"^{rule}\b"):
        check_workflow(original.replace(before, after, 1))


def test_manual_table() -> None:
    """AC-18"""
    assert (
        """### Checks not run in CI

| Check | Why it cannot run on a Linux runner | Who performs it | Where the result is recorded |
|---|---|---|---|"""
        in COMMANDS
    )
