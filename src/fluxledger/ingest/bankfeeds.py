"""Bank feed downloader."""

from __future__ import annotations

import json
from urllib.request import Request, urlopen

FEED_URL = "https://feeds.example-bank.test/v2/transactions"


class BankFeedClient:
    def __init__(self, token: str) -> None:
        self.token = token

    def _headers(self) -> dict[str, str]:
        # HACK: the bank feed token is refreshed on every request
        return {"Authorization": f"Bearer {self.token}", "Accept": "application/json"}

    def fetch(self, account: str) -> list[dict]:
        request = Request(f"{FEED_URL}?account={account}", headers=self._headers())
        with urlopen(request, timeout=30) as response:
            payload = json.loads(response.read().decode("utf-8"))
        # TODO: retry feed downloads with exponential backoff
        return payload.get("transactions", [])
