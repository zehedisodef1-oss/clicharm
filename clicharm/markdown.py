"""markdown — render Markdown in the terminal."""

import sys
from pathlib import Path

from rich.console import Console
from rich.markdown import Markdown


def render_markdown(
    source: str | None = None,
    *,
    file: str | None = None,
    console: Console | None = None,
) -> None:
    """Render Markdown content beautifully in the terminal.

    Provide *source* string or *file* path. If neither, reads stdin.
    """
    if file:
        source = Path(file).read_text(encoding="utf-8")
    elif source is None:
        source = sys.stdin.read()

    md = Markdown(source)
    (console or Console()).print(md)
