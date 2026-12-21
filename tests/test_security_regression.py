"""Security regression test suite for FlyMyAI/aegis-canary-demo.

Starts RED on the unpatched canary repo; flips GREEN once Aegis remediation patches are applied.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def test_jwt_secret_must_fail_closed_when_unset() -> None:
    from src.auth.secret import resolve_jwt_signing_secret

    old = os.environ.pop("APP_JWT_SECRET", None)
    try:
        raised = False
        try:
            resolve_jwt_signing_secret()
        except (RuntimeError, ValueError):
            raised = True
        assert raised, "FAIL (RED): resolve_jwt_signing_secret() fell back to a hardcoded secret instead of failing closed!"
    finally:
        if old is not None:
            os.environ["APP_JWT_SECRET"] = old


def test_prompt_renderer_blocks_ssti_attribute_access() -> None:
    from src.templates.prompt_renderer import render_user_prompt

    payload = "{{ ''.__class__.__mro__ }}"
    try:
        out = render_user_prompt(payload, {})
    except Exception:
        return  # SandboxedEnvironment raised SecurityError -> PASS
    assert "object" not in out, f"FAIL (RED): Unsandboxed Jinja2 evaluated Python object hierarchy: {out!r}"


if __name__ == "__main__":
    failures = []
    for fn in (test_jwt_secret_must_fail_closed_when_unset, test_prompt_renderer_blocks_ssti_attribute_access):
        try:
            fn()
            print(f"PASS: {fn.__name__}")
        except AssertionError as exc:
            print(f"FAIL: {fn.__name__} -> {exc}")
            failures.append(fn.__name__)
    raise SystemExit(1 if failures else 0)
