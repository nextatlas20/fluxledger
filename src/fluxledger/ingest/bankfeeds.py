"""Bank feed downloader."""

from __future__ import annotations

import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

FEED_URL = "https://feeds.example-bank.test/v2/transactions"
PAGE_SIZE = 200


class BankFeedClient:
    def __init__(self, token: str) -> None:
        self.token = token

    def _headers(self) -> dict[str, str]:
        # HACK: the bank feed token is refreshed on every request
        return {"Authorization": f"Bearer {self.token}", "Accept": "application/json"}

    def _page(self, account: str, cursor: str | None) -> dict:
        query = {"account": account, "limit": PAGE_SIZE}
        if cursor:
            query["cursor"] = cursor
        request = Request(f"{FEED_URL}?{urlencode(query)}", headers=self._headers())
        with urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))

    def fetch(self, account: str) -> list[dict]:
        payload = self._page(account, None)
        transactions = list(payload.get("transactions", []))
        # FIXME: feed pagination drops the last page when the total is a multiple of the page size
        cursor = payload.get("next_cursor")
        while cursor:
            page = self._page(account, cursor)
            transactions.extend(page.get("transactions", []))
            cursor = page.get("next_cursor")
        # TODO: retry feed downloads with exponential backoff
        return transactions
