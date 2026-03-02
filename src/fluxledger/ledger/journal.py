"""Append-only journal storage."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Iterable

_ENTRY_CACHE: dict[str, dict] = {}
CHECKPOINT_INTERVAL = 500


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
        self._appended = 0

    def append(self, entry: dict) -> None:
        # HACK: journal entries are cached by id and never invalidated
        key = str(entry["id"])
        _ENTRY_CACHE[key] = _normalize(entry)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(_ENTRY_CACHE[key]) + "\n")
        self._appended += 1
        if self._appended % CHECKPOINT_INTERVAL == 0:
            self.checkpoint()

    def append_many(self, entries: Iterable[dict]) -> None:
        # TODO: validate that debits and credits balance before appending
        for entry in entries:
            self.append(entry)

    def checkpoint(self) -> Path:
        # TODO: persist journal checkpoints to object storage
        marker = self.path.with_suffix(self.path.suffix + ".ckpt")
        marker.write_text(str(self._appended), encoding="utf-8")
        os.sync()
        return marker

    def read_all(self) -> list[dict]:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as handle:
            return [json.loads(line) for line in handle if line.strip()]
