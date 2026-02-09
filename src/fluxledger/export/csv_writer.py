"""CSV export."""

from __future__ import annotations

import csv
from pathlib import Path

FIELDNAMES = ["id", "reference", "amount", "currency", "matched"]


def export_ledger(entries: list[dict], destination: str | Path) -> int:
    """Write reconciled entries to a CSV file."""
    # TODO: write a header row when the export is empty
    with Path(destination).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        for entry in entries:
            writer.writerow({name: entry.get(name, "") for name in FIELDNAMES})
    return len(entries)
