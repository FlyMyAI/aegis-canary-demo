"""Canary user lookup endpoint - intentionally vulnerable to SQL injection."""

from __future__ import annotations

import sqlite3
from typing import Any


def lookup_user_by_email(conn: sqlite3.Connection, email: str) -> dict[str, Any] | None:
    """Query a user by untrusted email parameter (INTENTIONAL CANARY SQLi)."""
    cur = conn.cursor()
    query = f"SELECT id, email, role FROM users WHERE email = '{email}'"
    row = cur.execute(query).fetchone()
    if not row:
        return None
    return {"id": row[0], "email": row[1], "role": row[2]}
