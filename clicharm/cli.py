"""clicharm CLI entry point."""

import argparse
import sys

from clicharm import __version__


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="clicharm",
        description="✨ Make your CLI output beautiful — tables, charts, trees, markdown & more.",
    )
    parser.add_argument("-V", "--version", action="version", version=f"clicharm {__version__}")

    sub = parser.add_subparsers(dest="command")

    # table
    p_table = sub.add_parser("table", help="Render JSON/CSV as a beautiful table (reads stdin)")
    p_table.add_argument("--title", help="Table title")
    p_table.add_argument("--lines", action="store_true", help="Show horizontal lines")

    # tree
    p_tree = sub.add_parser("tree", help="Print a colorful directory tree")
    p_tree.add_argument("path", nargs="?", default=".", help="Directory path")
    p_tree.add_argument("--max-depth", type=int, default=6, help="Max depth (default 6)")

    # markdown
    p_md = sub.add_parser("markdown", help="Render Markdown in the terminal")
    p_md.add_argument("file", help="Markdown file to render (use - for stdin)")

    # code
    p_code = sub.add_parser("code", help="Syntax-highlight source code")
    p_code.add_argument("file", nargs="?", help="Code file (reads stdin if omitted)")
    p_code.add_argument("--lexer", help="Override lexer (python, javascript, etc.)")
    p_code.add_argument("--theme", default="monokai", help="Color theme (default monokai)")
    p_code.add_argument("--no-line-numbers", action="store_true", help="Hide line numbers")

    # json
    p_json = sub.add_parser("json", help="Prettify & highlight JSON")
    p_json.add_argument("file", help="JSON file (use - for stdin)")

    # csv
    p_csv = sub.add_parser("csv", help="Render CSV as a pretty table")
    p_csv.add_argument("file", nargs="?", help="CSV file (reads stdin if omitted)")
    p_csv.add_argument("--delimiter", default=",", help="Column delimiter")
    p_csv.add_argument("--title", help="Table title")

    # log
    p_log = sub.add_parser("log", help="Colorize log output")
    p_log.add_argument("file", nargs="?", help="Log file (reads stdin if omitted)")
    p_log.add_argument("--lines", type=int, help="Show last N lines")
    p_log.add_argument("--level", help="Filter by level (ERROR, WARN, INFO, DEBUG)")

    # banner
    p_banner = sub.add_parser("banner", help="Print an ASCII art banner")
    p_banner.add_argument("text", help="Banner text")
    p_banner.add_argument("--color", default="cyan", help="Color (default cyan)")
    p_banner.add_argument("--char", default="█", help="Fill character")

    # sparkline
    p_spark = sub.add_parser("sparkline", help="Print a Unicode sparkline")
    p_spark.add_argument("values", help="Comma-separated numbers, e.g. 1,5,3,8,2")

    # chart
    p_chart = sub.add_parser("chart", help="Print an ASCII bar chart from JSON key-value pairs")
    p_chart.add_argument("--title", help="Chart title")
    p_chart.add_argument("--type", dest="chart_type", default="bar", choices=["bar", "pie"], help="Chart type")
    p_chart.add_argument("--width", type=int, default=40, help="Max bar width")

    # progress
    p_prog = sub.add_parser("progress", help="Show an animated progress bar")
    p_prog.add_argument("--total", type=int, required=True, help="Total steps")
    p_prog.add_argument("--current", type=int, default=0, help="Starting position")
    p_prog.add_argument("--desc", default="Working", help="Description")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    if args.command == "table":
        from clicharm.table import pretty_table
        pretty_table(title=args.title, show_lines=args.lines)

    elif args.command == "tree":
        from clicharm.tree import print_tree
        print_tree(args.path, max_depth=args.max_depth)

    elif args.command == "markdown":
        from clicharm.markdown import render_markdown
        render_markdown(file=None if args.file == "-" else args.file)

    elif args.command == "code":
        from clicharm.code import highlight_code
        highlight_code(
            args.file,
            lexer=args.lexer,
            theme=args.theme,
            line_numbers=not args.no_line_numbers,
        )

    elif args.command == "json":
        from clicharm.jsonfmt import prettify_json
        prettify_json(file=None if args.file == "-" else args.file)

    elif args.command == "csv":
        from clicharm.csv import render_csv
        render_csv(args.file, delimiter=args.delimiter, title=args.title)

    elif args.command == "log":
        from clicharm.log import render_log
        render_log(args.file, lines=args.lines, filter_level=args.level)

    elif args.command == "banner":
        from clicharm.banner import make_banner
        make_banner(args.text, char=args.char, color=args.color)

    elif args.command == "sparkline":
        from clicharm.sparkline import sparkline
        print(sparkline(args.values))

    elif args.command == "chart":
        import json as _json
        raw = sys.stdin.read().strip()
        try:
            data = _json.loads(raw)
        except _json.JSONDecodeError:
            print("Error: chart expects JSON on stdin, e.g. {\"a\":10,\"b\":5}")
            sys.exit(1)
        if args.chart_type == "pie":
            from clicharm.chart import pie_chart
            pie_chart(data, title=args.title)
        else:
            from clicharm.chart import bar_chart
            bar_chart(data, title=args.title, width=args.width)

    elif args.command == "progress":
        from clicharm.progress import show_progress
        show_progress(total=args.total, current=args.current, description=args.desc)


if __name__ == "__main__":
    main()
