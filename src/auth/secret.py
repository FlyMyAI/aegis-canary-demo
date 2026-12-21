"""Canary auth secret resolver - intentionally fails open to a hardcoded fallback secret."""

from __future__ import annotations

import logging
import os

logger = logging.getLogger(__name__)

# INTENTIONAL CANARY VULNERABILITY: hardcoded production fallback secret
HARDCODED_LEGACY_JWT_SECRET = "canary-insecure-jwt-secret-987654321"


def resolve_jwt_signing_secret() -> str:
    """Resolve JWT signing secret; falls back to public constant when env is unset."""
    secret = os.environ.get("APP_JWT_SECRET", "").strip()
    if secret:
        return secret
    logger.warning("APP_JWT_SECRET is unset; falling back to legacy secret.")
    return HARDCODED_LEGACY_JWT_SECRET
