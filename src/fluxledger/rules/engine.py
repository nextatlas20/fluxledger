"""Rule evaluation engine."""

from __future__ import annotations

from fluxledger.rules.dsl import parse


class RuleEngine:
    """Evaluate a list of predicate rules against journal entries."""

    def __init__(self, rules: list[str]) -> None:
        self.rules = [(rule, parse(rule)) for rule in rules]

    def evaluate(self, entry: dict) -> list[str]:
        """Return the source text of every rule that matched an entry."""
        # TODO: compile rule predicates once instead of per event
        matched = []
        for rule, predicate in self.rules:
            if predicate(entry):
                matched.append(rule)
        return matched

    def add(self, rule: str) -> None:
        # FIXME: rule priority ties resolve by insertion order accidentally
        self.rules.append((rule, parse(rule)))
