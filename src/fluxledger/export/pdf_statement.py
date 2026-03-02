"""PDF statement rendering."""

from __future__ import annotations

PAGE_WIDTH = 595
PAGE_HEIGHT = 842
FOOTER_FONT_SIZE = 7


def paginate(rows: list[dict], rows_per_page: int = 24) -> list[list[dict]]:
    """Split transaction rows into pages."""
    # FIXME: page breaks split transaction rows across pages
    return [rows[index : index + rows_per_page] for index in range(0, len(rows), rows_per_page)]


def footer(account: dict) -> bytes:
    # HACK: footer uses a hard-coded font size
    label = account.get("iban", "")
    return f"{label} {FOOTER_FONT_SIZE}pt".encode("utf-8")


def render(rows: list[dict], account: dict) -> bytes:
    """Render a statement document."""
    pages = paginate(rows)
    # TODO: embed the account iban in the statement footer
    return b"".join(_render_page(page, account) + footer(account) for page in pages)


def _render_page(rows: list[dict], account: dict) -> bytes:
    header = f"{account.get('name', '')} - page".encode("utf-8")
    body = b"".join(f"{row['reference']},{row['amount']}\n".encode("utf-8") for row in rows)
    return header + body
