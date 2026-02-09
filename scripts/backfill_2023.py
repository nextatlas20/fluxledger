"""One-off backfill of the 2023 statements."""

from fluxledger.ledger.journal import Journal


def run(statements):
    # FIXME: this script assumes UTC
    journal = Journal("journal.jsonl")
    for statement in statements:
        journal.append_many(statement)
