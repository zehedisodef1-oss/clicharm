"""Code syntax highlighting with Rich."""

from __future__ import annotations

import sys
from pathlib import Path

from rich.console import Console
from rich.syntax import Syntax

_EXT_MAP = {
    ".py": "python", ".js": "javascript", ".ts": "typescript", ".tsx": "tsx",
    ".jsx": "jsx", ".rs": "rust", ".go": "go", ".rb": "ruby", ".java": "java",
    ".c": "c", ".cpp": "cpp", ".h": "c", ".cs": "csharp", ".php": "php",
    ".swift": "swift", ".kt": "kotlin", ".sql": "sql", ".sh": "bash",
    ".yaml": "yaml", ".yml": "yaml", ".toml": "toml", ".json": "json",
    ".xml": "xml", ".html": "html", ".css": "css", ".lua": "lua",
    ".dart": "dart", ".ex": "elixir", ".hs": "haskell",
}


def highlight_code(
    file: str | None = None,
    *,
    lexer: str | None = None,
    theme: str = "monokai",
    line_numbers: bool = True,
) -> None:
    """Print source code with syntax highlighting."""
    if file:
        with open(file) as f:
            text = f.read()
        if not lexer:
            name = Path(file).name.lower()
            if name == "dockerfile":
                lexer = "docker"
            elif name == "makefile":
                lexer = "makefile"
            else:
                lexer = _EXT_MAP.get(Path(file).suffix.lower(), "text")
    else:
        text = sys.stdin.read()
        lexer = lexer or "text"

    console = Console()
    syntax = Syntax(text, lexer, theme=theme, line_numbers=line_numbers, word_wrap=False)
    console.print(syntax)
