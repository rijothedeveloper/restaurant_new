"""Check Compose's normalized model with dummy values, without starting a server."""

import json
import os
import re
import subprocess


def image() -> str:
    result = subprocess.run(
        [
            "docker",
            "compose",
            "--env-file",
            os.devnull,
            "-f",
            "compose.yaml",
            "config",
            "--format",
            "json",
        ],
        env={
            **os.environ,
            "DEV_POSTGRES_PASSWORD": "unused",
            "TEST_POSTGRES_PASSWORD": "unused",
        },
        capture_output=True,
        check=False,
    )
    if result.returncode:
        raise SystemExit("Invalid Compose configuration")
    services = json.loads(result.stdout)["services"]
    if set(services) != {"dev", "test"}:
        raise SystemExit("Expected development and test services")
    pin = str(services["test"]["image"])
    if not re.fullmatch(r"postgres:18\.\d+-trixie@sha256:[a-f0-9]{64}", pin):
        raise SystemExit("Expected pinned PostgreSQL 18")
    for name, port in [("dev", "5432"), ("test", "5433")]:
        service = services[name]
        if service.get("network_mode") == "host" or service.get("privileged"):
            raise SystemExit("Unsafe Compose networking or privileges")
        ports = service.get("ports", [])
        if (
            len(ports) != 1
            or ports[0].get("host_ip") != "127.0.0.1"
            or ports[0].get("published") != port
            or ports[0]["target"] != 5432
        ):
            raise SystemExit("Unsafe Compose port")
        if service["image"] != pin or service.get("command") != [
            "postgres",
            "-c",
            "log_error_verbosity=terse",
        ]:
            raise SystemExit("Unexpected PostgreSQL configuration")
        volumes = service.get("volumes", [])
        if name == "dev":
            if (
                len(volumes) != 1
                or volumes[0]["type"] != "volume"
                or volumes[0]["target"] != "/var/lib/postgresql"
            ):
                raise SystemExit("Expected a named development volume")
        elif volumes or service.get("tmpfs") != ["/var/lib/postgresql"]:
            raise SystemExit("Expected temporary test storage")
    return pin


if __name__ == "__main__":
    image()
