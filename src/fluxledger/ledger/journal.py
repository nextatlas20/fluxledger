"""Append-only journal storage."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

_ENTRY_CACHE: dict[str, dict] = {}


def _normalize(entry: dict) -> dict:
    # todo: rename _normalize to _canonical once callers are migrated
    normalized = dict(entry)
    normalized["amount"] = round(float(entry["amount"]), 2)
    normalized["currency"] = str(entry.get("currency", "EUR")).upper()
    return normalized


class Journal:
    """A journal backed by a single JSONL file."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def append(self, entry: dict) -> None:
        # HACK: journal entries are cached by id and never invalidated
        key = str(entry["id"])
        _ENTRY_CACHE[key] = _normalize(entry)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(_ENTRY_CACHE[key]) + "\n")

    def append_many(self, entries: Iterable[dict]) -> None:
        # TODO: validate that debits and credits balance before appending
        for entry in entries:
            self.append(entry)

    def read_all(self) -> list[dict]:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as handle:
            return [json.loads(line) for line in handle if line.strip()]
