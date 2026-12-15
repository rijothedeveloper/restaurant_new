"""Install the pinned upstream binary after verifying the release digest."""

import hashlib
import platform
import urllib.request
from pathlib import Path

VERSION = "2.39.0"
BIN = Path(".cache/dbmate")
DIGESTS = {
    ("Darwin", "arm64"): (
        "macos-arm64",
        "5584c239ed66c978f0a40a6c0b87de53e5322beec722ddf9de8cd97325148c4e",
    ),
    ("Linux", "x86_64"): (
        "linux-amd64",
        "a11ed8783821c7b43bb00b5e9a25ff01114826576077c496907830d691ed7b5c",
    ),
}


def install() -> None:
    target, digest = DIGESTS[platform.system(), platform.machine()]
    if BIN.is_file() and hashlib.sha256(BIN.read_bytes()).hexdigest() == digest:
        return
    url = f"https://github.com/amacneil/dbmate/releases/download/v{VERSION}/dbmate-{target}"
    with urllib.request.urlopen(url, timeout=60) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise SystemExit("dbmate checksum mismatch")
    BIN.parent.mkdir(exist_ok=True)
    BIN.write_bytes(data)
    BIN.chmod(0o755)


if __name__ == "__main__":
    install()
