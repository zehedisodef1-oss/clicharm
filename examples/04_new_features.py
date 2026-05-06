"""Example: CSV, log, code, and chart features."""

from clicharm import render_csv, render_log, bar_chart, pie_chart

# CSV rendering
print("=== CSV Demo ===")
csv_data = "name,role,experience\nAlice,Backend,5\nBob,Frontend,3\nCharlie,DevOps,7"
render_csv(csv_data)

# Log colorization
print("\n=== Log Demo ===")
log_data = """2024-01-01 10:00:00 INFO Server started on port 8080
2024-01-01 10:00:01 WARN Configuration file not found, using defaults
2024-01-01 10:00:05 ERROR Database connection refused
2024-01-01 10:00:06 INFO Retrying connection...
2024-01-01 10:00:07 DEBUG Connection attempt 2
2024-01-01 10:00:10 CRITICAL Out of memory"""
render_log(log_data)

# Bar chart
print("\n=== Bar Chart ===")
bar_chart({"Python": 35, "JavaScript": 25, "Rust": 15, "Go": 12, "TypeScript": 10})

# Pie chart
print("\n=== Pie Chart ===")
pie_chart({"Frontend": 40, "Backend": 35, "DevOps": 15, "Testing": 10})
