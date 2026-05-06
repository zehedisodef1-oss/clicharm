# ✨ clicharm

[![PyPI version](https://img.shields.io/pypi/v/clicharm?color=blue)](https://pypi.org/project/clicharm/)
[![Python](https://img.shields.io/pypi/pyversions/clicharm?color=green)](https://pypi.org/project/clicharm/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![CI](https://github.com/zehedisodef1-oss/clicharm/actions/workflows/ci.yml/badge.svg)](https://github.com/zehedisodef1-oss/clicharm/actions/workflows/ci.yml)

**Make your CLI output beautiful.** Tables, charts, trees, markdown, code highlighting, sparklines, banners & more — all in one tool.

```bash
cat data.json | clicharm table
```

That one command turns raw JSON into a gorgeous, colored terminal table. But that's just the start.

## ✨ Features

| Command | What it does |
|---|---|
| `clicharm table` | JSON/CSV → beautiful table |
| `clicharm chart` | ASCII bar & pie charts |
| `clicharm tree` | Directory tree with emoji 🐍📄📋 |
| `clicharm markdown` | Render markdown in terminal |
| `clicharm code` | Syntax-highlighted code |
| `clicharm json` | JSON prettify + highlight |
| `clicharm csv` | CSV → pretty table |
| `clicharm log` | Colorized log viewer |
| `clicharm banner` | ASCII art banners (customizable) |
| `clicharm sparkline` | Mini inline charts ▁▂▃▄▅▆▇█ |
| `clicharm progress` | Animated progress bars |

Everything is **pipe-friendly** — just pipe data in and get beauty out.

## 🚀 Install

```bash
pip install clicharm
```

## 📖 Usage

### Pretty Tables

```bash
# From JSON (pipe)
echo '[{"name":"Alice","age":30},{"name":"Bob","age":25}]' | clicharm table

# With title and lines
cat data.json | clicharm table --title "Users" --lines
```

### ASCII Charts

```bash
# Bar chart from JSON
echo '{"Python":35,"JavaScript":25,"Rust":15,"Go":12}' | clicharm chart

# Pie chart
echo '{"Frontend":40,"Backend":35,"DevOps":15}' | clicharm chart --type pie

# With title
echo '{"a":10,"b":20}' | clicharm chart --title "Results"
```

### Directory Tree

```bash
clicharm tree /path/to/project
clicharm tree . --max-depth 3
```

### Markdown Rendering

```bash
clicharm markdown README.md
# From stdin
echo "# Hello **World**" | clicharm markdown -
```

### Code Highlighting

```bash
clicharm code main.py
clicharm code app.js --theme monokai
cat script.sh | clicharm code --lexer bash
```

### JSON Prettify

```bash
clicharm json data.json
cat messy.json | clicharm json -
```

### CSV Viewer

```bash
cat data.csv | clicharm csv
clicharm csv report.csv --title "Report"
```

### Log Viewer

```bash
clicharm log app.log --level ERROR
clicharm log server.log --lines 50
tail -f app.log | clicharm log
```

### Banners

```bash
clicharm banner "Hello World"
clicharm banner "DEPLOY" --color green --char █
```

### Sparklines

```bash
clicharm sparkline "1,5,3,8,2,7,4,9,1,6"
```

### Progress Bar

```bash
clicharm progress --total 100 --current 50 --desc "Building"
```

## 🐍 Library API

Use clicharm as a Python library:

```python
from clicharm import (
    pretty_table, sparkline, make_banner,
    bar_chart, pie_chart, render_csv,
    render_log, highlight_code, show_progress,
)

# Pretty table from list of dicts
pretty_table([{"name": "Alice", "age": 30}])

# Sparkline
print(sparkline([3, 5, 8, 12, 18, 24, 28]))

# Banner
make_banner("CLI", color="cyan")

# Charts
bar_chart({"a": 10, "b": 20})
pie_chart({"Frontend": 40, "Backend": 35})
```

## 🆚 Comparison

| Feature | clicharm | rich (CLI) | jq | csvlook |
|---|---|---|---|---|
| Pretty tables | ✅ | ✅ | ❌ | ✅ |
| Charts (bar/pie) | ✅ | ❌ | ❌ | ❌ |
| Directory tree | ✅ | ❌ | ❌ | ❌ |
| Markdown render | ✅ | ✅ | ❌ | ❌ |
| Code highlighting | ✅ | ❌ | ❌ | ❌ |
| Sparklines | ✅ | ❌ | ❌ | ❌ |
| ASCII banners | ✅ | ❌ | ❌ | ❌ |
| Log colorizer | ✅ | ❌ | ❌ | ❌ |
| Library + CLI | ✅ | ✅ | ❌ | ❌ |
| Pipe-friendly | ✅ | ✅ | ✅ | ❌ |

## 🗺️ Roadmap

- [ ] HTML output mode
- [ ] Custom themes
- [ ] Watch mode for live data
- [ ] TUI dashboard mode
- [ ] Image rendering in terminal

## 📄 License

[MIT](LICENSE) — use it however you like.
