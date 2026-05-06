"""Colorized log file viewer."""

from __future__ import annotations

import re
import sys

_COLORS = {
    "ERROR": "\033[1;31m", "CRITICAL": "\033[1;31m", "FATAL": "\033[1;31m",
    "WARN": "\033[33m", "WARNING": "\033[33m",
    "INFO": "\033[32m",
    "DEBUG": "\033[36m", "TRACE": "\033[2;36m",
}
_RESET = "\033[0m"


def _colorize(line: str) -> str:
    upper = line.upper()
    for level, color in _COLORS.items():
        if level in upper:
            for variant in (level, level.capitalize(), level.lower()):
                if variant in line:
                    return line.replace(variant, f"{color}{variant}{_RESET}", 1)
    return line


def render_log(
    file: str | None = None,
    *,
    lines: int | None = None,
    filter_level: str | None = None,
) -> None:
    """Print log file with color-coded levels."""
    if file:
        with open(file) as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    log_lines = text.splitlines()

    if filter_level:
        level_upper = filter_level.upper()
        log_lines = [ln for ln in log_lines if level_upper in ln.upper()]

    if lines:
        log_lines = log_lines[-lines:]

    for ln in log_lines:
        print(_colorize(ln))
