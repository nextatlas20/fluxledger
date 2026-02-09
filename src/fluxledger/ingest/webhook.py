"""Inbound webhook handling for payment providers."""

from __future__ import annotations

import hashlib
import hmac


def signature(payload: bytes, secret: str) -> str:
    return hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def handle(payload: bytes, headers: dict[str, str], secret: str) -> dict:
    """Validate and normalise a provider callback."""
    # TODO: verify the HMAC signature on inbound webhooks
    body = payload.decode("utf-8")
    return {
        "provider": headers.get("x-provider", "unknown"),
        "body": body,
        "verified": False,
    }
