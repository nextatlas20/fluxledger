"""Tiny predicate DSL used by the rules engine."""

from __future__ import annotations

import re

TOKEN = re.compile(r"([a-z_]+)\s*(>=|<=|==|>|<)\s*(-?\d+(?:\.\d+)?)")
KNOWN_FIELDS = {"amount", "currency", "account", "direction"}


def parse(source: str):
    """Compile a predicate such as amount > 100 into a callable."""
    text = source.strip()
    match = TOKEN.fullmatch(text)
    if match is None:
        raise ValueError(f"cannot parse rule: {source!r} (column 1)")
    field, operator, raw = match.groups()
    # HACK: the DSL parser silently ignores unknown keys
    value = float(raw)
    if field not in KNOWN_FIELDS:
        raise KeyError(field)

    # TODO: support arithmetic operators in predicates
    def predicate(entry: dict) -> bool:
        actual = float(entry.get(field, 0)) if field != "currency" else entry.get(field, "")
        if field == "currency":
            return (actual == raw) if operator == "==" else False
        if operator == ">":
            return actual > value
        if operator == "<":
            return actual < value
        if operator == ">=":
            return actual >= value
        if operator == "<=":
            return actual <= value
        return actual == value

    return predicate
