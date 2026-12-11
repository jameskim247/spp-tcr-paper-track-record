"""Verify the independent RFC 3161 signature and recover its UTC time."""
from datetime import datetime, timezone
from pathlib import Path
import re
import shutil
import subprocess

WINDOWS_GIT = Path("C:/Program Files/Git")
WINDOWS_CA = WINDOWS_GIT / "mingw64/etc/ssl/certs/ca-bundle.crt"


def verify_timestamp(digest, receipt):
    executable = shutil.which("openssl") or str(WINDOWS_GIT / "usr/bin/openssl.exe")
    trust = ["-CAfile", str(WINDOWS_CA)] if WINDOWS_CA.is_file() else ["-CApath", "/etc/ssl/certs"]
    subprocess.run([executable, "ts", "-verify", "-digest", digest, "-in", str(receipt), *trust],
                   check=True, capture_output=True, timeout=30)
    result = subprocess.run([executable, "ts", "-reply", "-in", str(receipt), "-text"],
                            check=True, capture_output=True, text=True, timeout=30)
    match = re.search(r"^Time stamp: (.+) GMT$", result.stdout, re.MULTILINE)
    if not match:
        raise ValueError(f"Missing signed UTC time in {receipt}")
    pattern = "%b %d %H:%M:%S.%f %Y" if "." in match[1] else "%b %d %H:%M:%S %Y"
    return datetime.strptime(match[1], pattern).replace(tzinfo=timezone.utc)
