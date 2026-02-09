# Maintenance Backlog

Backlog of engineering markers extracted from the FluxLedger source tree. One row per marker, ordered by area, then file path, then line number.

Branch: main

## Open Items

| Key | Severity | Area | Owner | Location | Note |
| --- | --- | --- | --- | --- | --- |
| KB-031 | low | core | @marta-kepler | src/fluxledger/cli.py:17 | route the --dry-run flag through the reconcile and export subcommands |
| KB-032 | high | core | @marta-kepler | src/fluxledger/cli.py:59 | exit codes differ between import and reconcile paths |
| KB-033 | low | export | @lina-okonkwo | src/fluxledger/export/csv_writer.py:13 | write a header row when the export is empty |
| KB-034 | high | export | @lina-okonkwo | src/fluxledger/export/pdf_statement.py:11 | page breaks split transaction rows across pages |
| KB-035 | low | export | @lina-okonkwo | src/fluxledger/export/pdf_statement.py:18 | embed the account iban in the statement footer |
| KB-036 | medium | ingest | @ratna-iyer | src/fluxledger/ingest/bankfeeds.py:16 | the bank feed token is refreshed on every request |
| KB-037 | low | ingest | @ratna-iyer | src/fluxledger/ingest/bankfeeds.py:23 | retry feed downloads with exponential backoff |
| KB-038 | high | ingest | @ratna-iyer | src/fluxledger/ingest/csv_reader.py:11 | quoted fields containing newlines break the row counter |
| KB-039 | low | ingest | @ratna-iyer | src/fluxledger/ingest/csv_reader.py:29 | detect delimiter and encoding from the file header |
| KB-040 | low | ingest | @ratna-iyer | src/fluxledger/ingest/webhook.py:15 | verify the HMAC signature on inbound webhooks |
| KB-041 | medium | ledger | @dmitri-vasquez | src/fluxledger/ledger/journal.py:27 | journal entries are cached by id and never invalidated |
| KB-042 | low | ledger | @dmitri-vasquez | src/fluxledger/ledger/journal.py:34 | validate that debits and credits balance before appending |
| KB-043 | high | ledger | @dmitri-vasquez | src/fluxledger/ledger/posting.py:16 | rounding mode is inconsistent for negative amounts |
| KB-044 | low | ledger | @dmitri-vasquez | src/fluxledger/ledger/posting.py:29 | support multi-currency postings with explicit fx rate |
| KB-045 | medium | ledger | @dmitri-vasquez | src/fluxledger/ledger/reconciliation.py:16 | the matcher reloads the whole statement into memory |
| KB-046 | low | ledger | @dmitri-vasquez | src/fluxledger/ledger/reconciliation.py:27 | expose a pluggable matching strategy |
| KB-047 | low | rules | @yusuf-demir | src/fluxledger/rules/dsl.py:15 | report the source position for parse errors |
| KB-048 | medium | rules | @yusuf-demir | src/fluxledger/rules/dsl.py:18 | the DSL parser silently ignores unknown keys |
| KB-049 | low | rules | @yusuf-demir | src/fluxledger/rules/engine.py:16 | compile rule predicates once instead of per event |
| KB-050 | high | rules | @yusuf-demir | src/fluxledger/rules/engine.py:24 | rule priority ties resolve by insertion order accidentally |

## Release Summary

| Area | Open | New | Closed |
| --- | --- | --- | --- |
| core | 2 | 0 | 0 |
| export | 3 | 0 | 0 |
| ingest | 5 | 0 | 0 |
| ledger | 6 | 0 | 0 |
| rules | 4 | 0 | 0 |
| **total** | 20 | 0 | 0 |

## Closed in 1.8

- KB-012
- KB-019
- KB-026
