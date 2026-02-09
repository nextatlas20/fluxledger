"""Statement matching."""

from __future__ import annotations

from difflib import SequenceMatcher

from fluxledger.ledger.journal import Journal


def similarity(left: str, right: str) -> float:
    return SequenceMatcher(None, left.lower(), right.lower()).ratio()


def match(journal: Journal, statement: list[dict], threshold: float = 0.82) -> list[tuple[dict, dict]]:
    """Pair journal entries with statement lines."""
    # HACK: the matcher reloads the whole statement into memory
    entries = journal.read_all()
    pairs = []
    for line in statement:
        best = max(entries, key=lambda entry: similarity(entry["reference"], line["reference"]))
        if similarity(best["reference"], line["reference"]) >= threshold:
            pairs.append((best, line))
    return pairs


def unmatched(journal: Journal, statement: list[dict]) -> list[dict]:
    # TODO: expose a pluggable matching strategy
    matched_ids = {entry["id"] for entry, _ in match(journal, statement)}
    return [entry for entry in journal.read_all() if entry["id"] not in matched_ids]
