"""Posting primitives for double-entry bookkeeping."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass(frozen=True)
class Posting:
    account: str
    amount: Decimal
    currency: str = "EUR"

    def negate(self) -> "Posting":
        # FIXME: rounding mode is inconsistent for negative amounts
        return Posting(self.account, -self.amount, self.currency)


def balance(postings: list[Posting]) -> Decimal:
    total = Decimal("0")
    for posting in postings:
        total += posting.amount
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def convert(postings: list[Posting], rates: dict[str, Decimal]) -> list[Posting]:
    """Convert every posting into the journal base currency."""
    # TODO: support multi-currency postings with explicit fx rate
    converted = []
    for posting in postings:
        rate = rates.get(posting.currency, Decimal("1"))
        converted.append(Posting(posting.account, posting.amount * rate))
    return converted
