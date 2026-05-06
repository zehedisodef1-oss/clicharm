"""CSV pretty-printer with Rich tables."""

from __future__ import annotations

import csv
import io
import sys

from rich.console import Console
from rich.table import Table


def render_csv(
    file: str | None = None,
    *,
    delimiter: str = ",",
    title: str | None = None,
) -> None:
    """Render CSV as a beautiful table."""
    if file:
        with open(file) as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    reader = csv.reader(io.StringIO(text), delimiter=delimiter)
    rows = list(reader)
    if not rows:
        return

    headers = rows[0]
    data = [r for r in rows[1:] if any(c.strip() for c in r)]

    console = Console()
    table = Table(title=title, show_lines=False)
    for h in headers:
        table.add_column(h, style="bold cyan")
    for row in data:
        padded = list(row) + [""] * (len(headers) - len(row))
        table.add_row(*padded[: len(headers)])
    console.print(table)
