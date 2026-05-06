#!/usr/bin/env python3
"""Example: Banner, markdown, and JSON prettify."""

from clicharm import make_banner, render_markdown, prettify_json

# ASCII banner
make_banner("HELLO")
print()

# Markdown
render_markdown(source="""
## clicharm Demo

This is a **beautiful** CLI tool with:

- Tables
- Charts
- Sparklines
- Trees
- Markdown rendering

```python
from clicharm import pretty_table
pretty_table([{"a": 1, "b": 2}])
```
""")

print()

# JSON prettify
prettify_json('{"name":"clicharm","version":"0.1.0","tags":["cli","terminal","beautiful"]}')
