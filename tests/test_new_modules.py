"""Tests for new clicharm modules: code, csv, log, progress."""

from clicharm.code import highlight_code
from clicharm.csv import render_csv
from clicharm.log import render_log
from clicharm.chart import bar_chart, pie_chart


def test_chart_bar_with_data():
    bar_chart({"a": 10, "b": 20})


def test_chart_pie_with_data():
    pie_chart({"a": 10, "b": 20, "c": 30})


def test_chart_pie_empty():
    pie_chart({})


def test_csv_empty():
    render_csv(None)  # Should handle gracefully
