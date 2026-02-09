# FluxLedger

FluxLedger reconciles bank statement exports against an append-only double-entry
journal. It is used by the treasury team to close the monthly books.

## Layout

- `src/fluxledger/ledger` - journal storage, postings and statement matching
- `src/fluxledger/ingest` - statement readers, webhook and bank feed clients
- `src/fluxledger/export` - CSV and PDF statement rendering
- `src/fluxledger/rules` - predicate DSL and rule engine
- `docs/BACKLOG.md` - the maintenance backlog for the current release train
- `docs/OWNERS.md` - area owners

## Release train

`main` tracks the last shipped release (1.8). Work for the next release lands on
`release/2.1`.

## Development

```bash
python -m pytest
python -m fluxledger.cli import statement.csv
```
