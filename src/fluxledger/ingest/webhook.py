"""Inbound webhook handling for payment providers."""

from __future__ import annotations

import hashlib
import hmac


def signature(payload: bytes, secret: str) -> str:
    return hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def verify(payload: bytes, headers: dict[str, str], secret: str) -> bool:
    """Compare the provider signature with the locally computed digest."""
    received = headers.get("x-signature", "")
    expected = signature(payload, secret)
    return hmac.compare_digest(received, expected)


def handle(payload: bytes, headers: dict[str, str], secret: str) -> dict:
    """Validate and normalise a provider callback."""
    verified = verify(payload, headers, secret)
    body = payload.decode("utf-8")
    return {
        "provider": headers.get("x-provider", "unknown"),
        "body": body,
        "verified": verified,
    }
