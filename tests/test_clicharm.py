"""Simple tests for clicharm library functions."""

import json
from clicharm.sparkline import sparkline
from clicharm.banner import make_banner
from clicharm.chart import bar_chart
from clicharm.table import pretty_table
from clicharm.jsonfmt import prettify_json
from clicharm.markdown import render_markdown


def test_sparkline_basic():
    result = sparkline([1, 5, 3, 8, 2])
    assert len(result) == 5
    assert all(c in "▁▂▃▄▅▆▇█" for c in result)


def test_sparkline_string_input():
    result = sparkline("1,5,3,8,2")
    assert len(result) == 5


def test_sparkline_empty():
    assert sparkline([]) == ""
    assert sparkline("") == ""


def test_sparkline_flat():
    result = sparkline([3, 3, 3])
    assert result == "▁▁▁"


def test_table_empty():
    """pretty_table with empty list should not crash."""
    pretty_table([])


def test_chart_empty():
    bar_chart({})


def test_json_prettify_invalid():
    """Invalid JSON should print error, not crash."""
    prettify_json("{invalid}")


def test_markdown_render():
    """Markdown render should not crash."""
    render_markdown(source="# Hello\n\nWorld")


def test_banner_no_crash():
    """Banner should not crash."""
    make_banner("HI")


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
