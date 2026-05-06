"""tree — colorful directory tree listing."""

import os
from pathlib import Path

from rich.tree import Tree
from rich.console import Console
from rich.filesize import decimal


def print_tree(
    path: str = ".",
    *,
    max_depth: int = 6,
    console: Console | None = None,
) -> None:
    """Print a colorful directory tree."""
    root = Path(path).resolve()
    tree = Tree(f"📁 [bold cyan]{root.name}[/]", guide_style="dim")

    def _build(node: Tree, directory: Path, depth: int) -> None:
        if depth >= max_depth:
            return
        try:
            entries = sorted(directory.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
        except PermissionError:
            node.add("[dim red]<permission denied>[/]")
            return

        for entry in entries[:200]:  # cap entries
            if entry.name.startswith(".") and entry.name not in (".env",):
                continue
            if entry.is_dir():
                branch = node.add(f"📂 [bold]{entry.name}[/]")
                _build(branch, entry, depth + 1)
            else:
                size = decimal(entry.stat().st_size)
                icon = _icon(entry.suffix)
                node.add(f"{icon} {entry.name} [dim]({size})[/]")

    _build(tree, root, 0)
    (console or Console()).print(tree)


def _icon(suffix: str) -> str:
    mapping = {
        ".py": "🐍", ".js": "📜", ".ts": "📘", ".json": "📋", ".md": "📝",
        ".yaml": "⚙️", ".yml": "⚙️", ".toml": "⚙️", ".csv": "📊",
        ".txt": "📄", ".html": "🌐", ".css": "🎨", ".sh": "🔧",
    }
    return mapping.get(suffix, "📄")
