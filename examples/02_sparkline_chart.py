#!/usr/bin/env python3
"""Example: Sparklines and bar charts."""

from clicharm import sparkline, bar_chart

# Sparkline from a list
print("CPU Usage:", sparkline([23, 45, 67, 89, 56, 34, 78, 90, 12, 55]))

# Sparkline from a string
print("Memory:   ", sparkline("80,75,60,50,45,55,70,85,90,65"))

# Bar chart
bar_chart(
    {"React": 42, "Vue": 28, "Svelte": 15, "Angular": 12, "Solid": 8},
    title="Framework Popularity",
)
