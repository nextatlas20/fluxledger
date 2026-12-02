# Maintenance Backlog

Backlog of engineering markers extracted from the FluxLedger source tree. One row per marker, ordered by area, then file path, then line number.

Branch: release/2.1

## Open Items

| Key | Severity | Area | Owner | Location | Note |
| --- | --- | --- | --- | --- | --- |
| KB-051 | low | core | @marta-kepler | src/fluxledger/cli.py:34 | add a fluxledger doctor subcommand for environment checks |
| KB-032 | high | core | @marta-kepler | src/fluxledger/cli.py:71 | exit codes differ between import and reconcile paths |
| KB-034 | high | export | @lina-okonkwo | src/fluxledger/export/pdf_statement.py:12 | page breaks split transaction rows across pages |
| KB-052 | medium | export | @lina-okonkwo | src/fluxledger/export/pdf_statement.py:17 | footer uses a hard-coded font size |
| KB-035 | low | export | @lina-okonkwo | src/fluxledger/export/pdf_statement.py:25 | embed the account iban in the statement footer |
| KB-036 | medium | ingest | @ratna-iyer | src/fluxledger/ingest/bankfeeds.py:18 | the bank feed token is refreshed on every request |
| KB-053 | high | ingest | @ratna-iyer | src/fluxledger/ingest/bankfeeds.py:32 | feed pagination drops the last page when the total is a multiple of the page size |
| KB-037 | low | ingest | @ratna-iyer | src/fluxledger/ingest/bankfeeds.py:38 | retry feed downloads with exponential backoff |
| KB-054 | medium | ingest | @ratna-iyer | src/fluxledger/ingest/csv_reader.py:14 | memory-map large files instead of readlines |
| KB-038 | high | ingest | @ratna-iyer | src/fluxledger/ingest/csv_reader.py:15 | quoted fields containing newlines break the row counter |
| KB-039 | low | ingest | @ratna-iyer | src/fluxledger/ingest/csv_reader.py:38 | detect delimiter and encoding from the file header |
| KB-041 | medium | ledger | @dmitri-vasquez | src/fluxledger/ledger/journal.py:30 | journal entries are cached by id and never invalidated |
| KB-042 | low | ledger | @dmitri-vasquez | src/fluxledger/ledger/journal.py:40 | validate that debits and credits balance before appending |
| KB-055 | low | ledger | @dmitri-vasquez | src/fluxledger/ledger/journal.py:45 | persist journal checkpoints to object storage |
| KB-043 | high | ledger | @dmitri-vasquez | src/fluxledger/ledger/posting.py:18 | rounding mode is inconsistent for negative amounts |
| KB-056 | high | ledger | @dmitri-vasquez | src/fluxledger/ledger/reconciliation.py:21 | fx conversion is applied twice for cross-currency matches |
| KB-045 | medium | ledger | @dmitri-vasquez | src/fluxledger/ledger/reconciliation.py:28 | the matcher reloads the whole statement into memory |
| KB-046 | low | ledger | @dmitri-vasquez | src/fluxledger/ledger/reconciliation.py:39 | expose a pluggable matching strategy |
| KB-048 | medium | rules | @yusuf-demir | src/fluxledger/rules/dsl.py:18 | the DSL parser silently ignores unknown keys |
| KB-057 | low | rules | @yusuf-demir | src/fluxledger/rules/dsl.py:23 | support arithmetic operators in predicates |
| KB-049 | low | rules | @yusuf-demir | src/fluxledger/rules/engine.py:16 | compile rule predicates once instead of per event |
| KB-058 | low | rules | @yusuf-demir | src/fluxledger/rules/engine.py:25 | add a dry-run mode for rule evaluation |
| KB-050 | high | rules | @yusuf-demir | src/fluxledger/rules/engine.py:33 | rule priority ties resolve by insertion order accidentally |

## Release Summary

| Area | Open | New | Closed |
| --- | --- | --- | --- |
| core | 2 | 1 | 1 |
| export | 3 | 1 | 1 |
| ingest | 6 | 2 | 1 |
| ledger | 7 | 2 | 1 |
| rules | 5 | 2 | 1 |
| **total** | 23 | 8 | 5 |

## Closed in 2.1

- KB-031
- KB-033
- KB-040
- KB-044
- KB-047

## Closed in 1.8

- KB-012
- KB-019
- KB-026
