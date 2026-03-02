"""CSV export."""

from __future__ import annotations

import csv
from pathlib import Path

FIELDNAMES = ["id", "reference", "amount", "currency", "matched"]


def export_ledger(entries: list[dict], destination: str | Path) -> int:
    """Write reconciled entries to a CSV file."""
    with Path(destination).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        for entry in entries:
            writer.writerow({name: entry.get(name, "") for name in FIELDNAMES})
    return len(entries)
