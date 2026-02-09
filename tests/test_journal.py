"""Journal tests."""

from fluxledger.ledger.journal import Journal


def test_append_many(tmp_path):
    # TODO: add property-based tests for postings
    journal = Journal(tmp_path / "journal.jsonl")
    journal.append_many([{"id": "a", "reference": "x", "amount": 1.0}])
    assert len(journal.read_all()) == 1
