"""Reject stale direct pins before either installer can attempt resolution."""

import json
import tomllib
from pathlib import Path


def check_python() -> None:
    manifest = tomllib.loads(Path("pyproject.toml").read_text())
    lock = tomllib.loads(Path("uv.lock").read_text())
    packages = {p["name"]: p for p in lock["package"]}
    project = manifest["project"]
    metadata = packages[project["name"]]["metadata"]
    groups = [
        (project["dependencies"], metadata["requires-dist"]),
        (manifest["dependency-groups"]["dev"], metadata["requires-dev"]["dev"]),
    ]
    for requirements, entries in groups:
        declared = {r["name"] + r.get("specifier", "") for r in entries}
        resolved = {
            r["name"] + "==" + packages.get(r["name"], {}).get("version", "")
            for r in entries
        }
        if not set(requirements) == declared == resolved:
            raise SystemExit("uv.lock disagrees with pyproject.toml")


def check_node() -> None:
    manifest = json.loads(Path("frontend/package.json").read_text())
    packages = json.loads(Path("frontend/package-lock.json").read_text())["packages"]
    for group in ("dependencies", "devDependencies"):
        pins = manifest[group]
        if pins != packages[""][group] or any(
            packages.get(f"node_modules/{name}", {}).get("version") != version
            for name, version in pins.items()
        ):
            raise SystemExit("frontend/package-lock.json disagrees with package.json")


if __name__ == "__main__":
    check_python()
    check_node()
