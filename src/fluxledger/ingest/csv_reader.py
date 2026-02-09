"""Reader for bank statement CSV exports."""

from __future__ import annotations

import csv
from pathlib import Path


def read_statement(path: str | Path) -> list[dict]:
    """Read a statement export into journal entries."""
    # FIXME: quoted fields containing newlines break the row counter
    rows = []
    source = Path(path)
    with source.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for index, row in enumerate(reader, start=2):
            rows.append(
                {
                    "id": f"{source.stem}-{index}",
                    "reference": row.get("reference", "").strip(),
                    "amount": row.get("amount", "0"),
                    "currency": row.get("currency", "EUR"),
                }
            )
    return rows


def sniff_dialect(path: str | Path) -> dict:
    # TODO: detect delimiter and encoding from the file header
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        sample = handle.read(4096)
    return {"delimiter": ";", "encoding": "utf-8", "sample_bytes": len(sample)}
