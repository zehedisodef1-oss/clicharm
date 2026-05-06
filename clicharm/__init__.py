"""clicharm — Make your CLI output beautiful."""

__version__ = "0.1.0"

from clicharm.table import pretty_table
from clicharm.sparkline import sparkline
from clicharm.tree import print_tree
from clicharm.chart import bar_chart, pie_chart
from clicharm.markdown import render_markdown
from clicharm.jsonfmt import prettify_json
from clicharm.banner import make_banner
from clicharm.code import highlight_code
from clicharm.csv import render_csv
from clicharm.log import render_log
from clicharm.progress import show_progress

__all__ = [
    "pretty_table",
    "sparkline",
    "print_tree",
    "bar_chart",
    "pie_chart",
    "render_markdown",
    "prettify_json",
    "make_banner",
    "highlight_code",
    "render_csv",
    "render_log",
    "show_progress",
]
