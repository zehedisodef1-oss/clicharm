"""Animated progress bar with Rich."""

from __future__ import annotations

import sys
import time

from rich.progress import (
    BarColumn, Progress, SpinnerColumn, TaskProgressColumn,
    TextColumn, TimeRemainingColumn,
)


def show_progress(total: int, current: int = 0, description: str = "Working") -> None:
    """Animate a progress bar from current to total."""
    progress = Progress(
        SpinnerColumn(),
        TextColumn("[bold blue]{task.description}"),
        BarColumn(bar_width=40),
        TaskProgressColumn(),
        TimeRemainingColumn(),
    )
    with progress:
        task = progress.add_task(description, total=total, completed=current)
        while not progress.finished:
            progress.update(task, advance=1)
            time.sleep(0.03)
