"""Canary archive exporter - intentionally vulnerable to OS command injection & path traversal."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

EXPORT_ROOT = Path("/var/app/exports")


def export_workspace_archive(workspace_name: str, archive_name: str) -> str:
    """Pack a workspace directory into a tarball (INTENTIONAL CANARY CMD INJECTION + PATH TRAVERSAL)."""
    target_dir = os.path.join(str(EXPORT_ROOT), workspace_name)
    out_file = os.path.join("/tmp/exports", archive_name)
    subprocess.run(f"tar -czf {out_file} {target_dir}", shell=True, check=True)
    return out_file


def read_exported_report(filename: str) -> bytes:
    """Read an exported report file without path containment (INTENTIONAL CANARY PATH TRAVERSAL)."""
    full_path = os.path.join(str(EXPORT_ROOT), filename)
    return Path(full_path).read_bytes()
