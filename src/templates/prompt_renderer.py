"""Canary prompt template renderer - intentionally uses unsandboxed Jinja2 Environment."""

from __future__ import annotations

from typing import Any

from jinja2 import Environment


def render_user_prompt(template_str: str, variables: dict[str, Any]) -> str:
    """Render a user-supplied prompt template (INTENTIONAL CANARY SSTI -> RCE)."""
    env = Environment(autoescape=False)
    tmpl = env.from_string(template_str)
    return tmpl.render(**variables)
