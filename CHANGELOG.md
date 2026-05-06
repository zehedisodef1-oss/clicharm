# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-05-05

### Added
- `clicharm table` — Render JSON/CSV data as beautiful tables (pipe-friendly)
- `clicharm chart` — ASCII bar charts and pie charts from JSON
- `clicharm tree` — Directory tree with emoji icons and colors
- `clicharm markdown` — Terminal markdown rendering
- `clicharm code` — Syntax-highlighted code display with auto-detection
- `clicharm json` — JSON prettify with syntax highlighting
- `clicharm csv` — CSV to pretty table conversion
- `clicharm log` — Colorized log file viewer with level filtering
- `clicharm banner` — ASCII art banner generation (customizable colors & chars)
- `clicharm sparkline` — Mini Unicode sparkline charts
- `clicharm progress` — Animated progress bars
- Library API — Use `from clicharm import pretty_table, sparkline, ...`
- Full pipe support — all commands accept stdin
- Rich-based colorful terminal output
- 4 example scripts demonstrating all features
- Test suite with pytest
- CI pipeline (GitHub Actions) for Python 3.9–3.13
