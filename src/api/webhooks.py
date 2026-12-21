"""Canary webhook delivery & URL preview - intentionally vulnerable to SSRF."""

from __future__ import annotations

import urllib.request
from typing import Any


def fetch_webhook_preview(webhook_url: str) -> dict[str, Any]:
    """Fetch arbitrary caller-supplied URL with no IP/scheme guard (INTENTIONAL CANARY SSRF)."""
    req = urllib.request.Request(webhook_url, method="GET")
    with urllib.request.urlopen(req, timeout=10) as resp:
        body = resp.read(65536).decode("utf-8", errors="replace")
        return {"status": resp.status, "body": body}
