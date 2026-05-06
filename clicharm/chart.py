"""chart — ASCII bar & pie charts."""

from __future__ import annotations

import math
from typing import Iterable

from rich.console import Console


_COLORS = [
    "cyan", "magenta", "green", "yellow", "blue",
    "red", "bright_cyan", "bright_magenta", "bright_green", "bright_yellow",
]


def bar_chart(
    data: dict[str, int | float] | Iterable[tuple[str, int | float]],
    *,
    title: str | None = None,
    width: int = 40,
    console: Console | None = None,
) -> None:
    """Print a horizontal bar chart."""
    if isinstance(data, dict):
        items = list(data.items())
    else:
        items = list(data)

    if not items:
        (console or Console()).print("[dim]No data.[/dim]")
        return

    max_val = max(v for _, v in items) or 1
    con = console or Console()

    if title:
        con.print(f"\n[bold]{title}[/]\n")

    for i, (label, value) in enumerate(items):
        bar_len = int(value / max_val * width)
        bar_str = "█" * bar_len
        color = _COLORS[i % len(_COLORS)]
        con.print(f"  {label:<20} [{color}]{bar_str}[/] [bold]{value}[/]")
    con.print()


def pie_chart(
    data: dict[str, int | float] | Iterable[tuple[str, int | float]],
    *,
    title: str | None = None,
    console: Console | None = None,
) -> None:
    """Print an ASCII pie chart with legend."""
    if isinstance(data, dict):
        items = list(data.items())
    else:
        items = list(data)

    if not items:
        (console or Console()).print("[dim]No data.[/dim]")
        return

    con = console or Console()
    total = sum(v for _, v in items)

    if title:
        con.print(f"\n[bold]{title}[/]\n")

    # Draw legend
    for i, (label, value) in enumerate(items):
        pct = value / total * 100 if total else 0
        color = _COLORS[i % len(_COLORS)]
        filled = int(pct / 5)
        bar = "●" * filled + "○" * (20 - filled)
        con.print(f"  [{color}]●[/] {label:<15} [{color}]{bar}[/] [bold]{pct:.1f}%[/] ({value})")
    con.print()
