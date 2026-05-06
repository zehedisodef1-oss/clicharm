#!/usr/bin/env python3
"""Example: Pretty-print a table from JSON data."""

from clicharm import pretty_table

data = [
    {"name": "Alice", "role": "Engineer", "score": 92},
    {"name": "Bob", "role": "Designer", "score": 87},
    {"name": "Carol", "role": "PM", "score": 95},
    {"name": "Dave", "role": "DevOps", "score": 88},
]

print("=== Team Scores ===")
pretty_table(data, title="Team Scores", show_lines=True)
