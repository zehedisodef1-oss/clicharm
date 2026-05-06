"""jsonfmt — prettify & syntax-highlight JSON."""

import sys
import json
from pathlib import Path

from rich.console import Console
from rich.syntax import Syntax
from rich.json import JSON as RichJSON


def prettify_json(
    source: str | None = None,
    *,
    file: str | None = None,
    console: Console | None = None,
) -> None:
    """Pretty-print JSON with syntax highlighting.

    Provide *source* string or *file* path. If neither, reads stdin.
    """
    con = console or Console()

    if file:
        source = Path(file).read_text(encoding="utf-8")
    elif source is None:
        source = sys.stdin.read()

    try:
        parsed = json.loads(source)
    except json.JSONDecodeError as exc:
        con.print(f"[bold red]Invalid JSON:[/bold red] {exc}")
        return

    pretty = json.dumps(parsed, indent=2, ensure_ascii=False)
    con.print(RichJSON(pretty))
