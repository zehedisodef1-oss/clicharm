"""pretty_table — render JSON/CSV data as a Rich table."""

import sys
import json
import csv
import io
from typing import Any, Iterable

from rich.table import Table
from rich.console import Console


def _data_from_stdin() -> list[dict[str, Any]]:
    """Read JSON or CSV from stdin."""
    raw = sys.stdin.read().strip()
    if not raw:
        return []

    # Try JSON first
    try:
        data = json.loads(raw)
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            return [data]
    except json.JSONDecodeError:
        pass

    # Fallback to CSV
    reader = csv.DictReader(io.StringIO(raw))
    return list(reader)


def pretty_table(
    data: list[dict[str, Any]] | None = None,
    *,
    title: str | None = None,
    style: str = "rounded",
    show_lines: bool = False,
    console: Console | None = None,
) -> None:
    """Print a beautiful table from a list of dicts.

    If *data* is ``None`` it reads from stdin (JSON or CSV).
    """
    if data is None:
        data = _data_from_stdin()

    if not data:
        console = console or Console()
        console.print("[dim]No data to display.[/dim]")
        return

    columns = list(data[0].keys())
    table = Table(title=title, show_lines=show_lines, show_header=True, header_style="bold cyan", border_style="bright_blue")

    for col in columns:
        table.add_column(str(col))

    for row in data:
        table.add_row(*(str(v) if v is not None else "" for v in row.values()))

    (console or Console()).print(table)
