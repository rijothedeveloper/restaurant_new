import re
from pathlib import Path

import pytest

WORKFLOW = Path(".github/workflows/ci.yml")
COMMANDS = Path("AGENTS.md").read_text().split("## Commands\n")[1]


def check_workflow(text: str) -> None:
    """AC-9 to AC-16. Allow only this job and these steps, including their inputs.

    Match the small YAML subset exactly so extra keys, shell lines and duplicate
    mappings fail closed without requiring a YAML parser or a workflow linter.
    """
    assert "secrets." not in text.lower()
    assert "pull_request_target" not in text
    header, steps = text.partition("    steps:\n")[::2]
    assert (
        header
        == """name: CI
on:
  pull_request:
    branches: [main]
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: ci-${{ github.event_name }}-${{ github.event.pull_request.number || github.run_id }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}

jobs:
  checks:
    name: checks
    runs-on: ubuntu-24.04
    timeout-minutes: 15
"""
    )
    setup, _, checks = steps.partition("      - name: Install dependencies\n")
    normalized = re.sub(
        r"@[0-9a-f]{40} # v\d+\.\d+\.\d+$", "@PIN", setup, flags=re.MULTILINE
    )
    assert normalized.count("@PIN") == 3 and "@PIN" not in setup
    assert (
        normalized
        == """      - uses: actions/checkout@PIN
        with:
          persist-credentials: false
      - uses: astral-sh/setup-uv@PIN
        with:
          version: "0.13.15"
          enable-cache: true
          cache-dependency-glob: uv.lock
      - name: Install Python
        run: uv python install
      - uses: actions/setup-node@PIN
        with:
          node-version-file: .node-version
          cache: npm
          cache-dependency-path: frontend/package-lock.json
"""
    )
    commands = dict(
        re.findall(r"^\| ([^|]+) \| `(make \w+)` \|$", COMMANDS, re.MULTILINE)
    )
    expected = f"        run: {commands['Install dependencies']}\n"
    for name in (
        "Lint",
        "Type check",
        "Unit tests",
        "Integration tests",
        "Build the screens",
    ):
        expected += f"      - name: {name}\n"
        expected += "        if: ${{ !cancelled() }}\n"
        expected += f"        run: {commands[name]}\n"
    assert checks == expected


def test_workflow() -> None:
    """AC-9 AC-10 AC-12 AC-14 AC-15 AC-16 and local parts of AC-11 AC-13"""
    check_workflow(WORKFLOW.read_text())


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("pull_request:", "pull_request_target:"),
        ("push:", "schedule:"),
        ("branches: [main]", "branches: [dev]"),
        ("workflow_dispatch:", "workflow_dispatch:\n  release:"),
        ("  push:", "    paths: ['*.py']\n  push:"),
        ("contents: read", "contents: write"),
        ("    name: checks", "    permissions: write-all\n    name: checks"),
        ("  checks:", "  other:"),
        ("name: checks", "name: different"),
        ("ubuntu-24.04", "self-hosted"),
        ("ubuntu-24.04", "ubuntu-latest-16-cores"),
        ("timeout-minutes: 15", "timeout-minutes: 16"),
        ("timeout-minutes: 15", ""),
        ("actions/checkout@", "third-party/checkout@"),
        ("setup-node@", "setup-node@v6 # "),
        ("group: ci-", "group: fixed # "),
        ("pull_request.number", "run_id"),
        ("cancel-in-progress:", "other:"),
        ("== 'pull_request'", "!= 'pull_request'"),
        ("uv.lock", "pyproject.toml"),
        ("frontend/package-lock.json", "frontend/package.json"),
        ("make lint", "make format"),
        ("!cancelled()", "success()"),
        ("    steps:", "    env: {PASSWORD: dummy}\n    steps:"),
        ("    steps:", "    env: {DATABASE_URL: dummy}\n    steps:"),
        ("make build", "echo ${{ secrets.VALUE }}"),
        ("make build", "make build\n      - run: deploy"),
        ("    steps:", "    services: {db: {image: postgres}}\n    steps:"),
    ],
)
def test_reject_mutation(before: str, after: str) -> None:
    """AC-16"""
    original = WORKFLOW.read_text()
    assert before in original
    with pytest.raises(AssertionError):
        check_workflow(original.replace(before, after, 1))


def test_manual_table() -> None:
    """AC-18"""
    assert (
        """### Checks not run in CI

| Check | Why it cannot run on a Linux runner | Who performs it | Where the result is recorded |
|---|---|---|---|"""
        in COMMANDS
    )
