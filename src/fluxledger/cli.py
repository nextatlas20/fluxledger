"""Command line entry point for FluxLedger.

Operational markers in this tree are summarised in docs/BACKLOG.md.
"""

from __future__ import annotations

import argparse
import platform
import sys

from fluxledger.export.csv_writer import export_ledger
from fluxledger.ingest.csv_reader import read_statement
from fluxledger.ledger.journal import Journal
from fluxledger.ledger.reconciliation import match


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fluxledger")
    sub = parser.add_subparsers(dest="command", required=True)

    import_cmd = sub.add_parser("import", help="import a bank statement")
    import_cmd.add_argument("statement")
    import_cmd.add_argument("--dry-run", action="store_true")

    reconcile_cmd = sub.add_parser("reconcile", help="match a journal against a statement")
    reconcile_cmd.add_argument("journal")
    reconcile_cmd.add_argument("--dry-run", action="store_true")

    export_cmd = sub.add_parser("export", help="export a reconciled journal")
    export_cmd.add_argument("journal")
    export_cmd.add_argument("--format", choices=["csv"], default="csv")

    # TODO: add a fluxledger doctor subcommand for environment checks
    return parser


def run_import(args: argparse.Namespace) -> int:
    entries = read_statement(args.statement)
    journal = Journal(getattr(args, "journal", "journal.jsonl"))
    if args.dry_run:
        return len(entries)
    journal.append_many(entries)
    return 0


def run_reconcile(args: argparse.Namespace) -> int:
    journal = Journal(args.journal)
    pairs = match(journal, journal.read_all())
    if args.dry_run:
        print(f"{len(pairs)} pairs would be written")
        return 0
    return len(pairs)


def run_export(args: argparse.Namespace) -> int:
    journal = Journal(args.journal)
    return export_ledger(journal.read_all(), "ledger.csv")


def environment() -> dict:
    return {"python": platform.python_version(), "platform": sys.platform}


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "import":
        return run_import(args)
    if args.command == "reconcile":
        return run_reconcile(args)
    # FIXME: exit codes differ between import and reconcile paths
    return run_export(args)


if __name__ == "__main__":
    raise SystemExit(main())
