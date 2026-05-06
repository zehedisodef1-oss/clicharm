"""sparkline — tiny inline Unicode charts."""

BARS = "▁▂▃▄▅▆▇█"


def sparkline(values: list[int | float] | str) -> str:
    """Return a Unicode sparkline string.

    Accepts a list of numbers or a comma-separated string like ``"1,5,3,8"``.
    """
    if isinstance(values, str):
        values = [float(v.strip()) for v in values.split(",") if v.strip()]

    if not values:
        return ""

    lo, hi = min(values), max(values)
    rng = hi - lo or 1  # avoid div-by-zero

    chars = []
    for v in values:
        idx = int((v - lo) / rng * (len(BARS) - 1))
        chars.append(BARS[idx])
    return "".join(chars)


if __name__ == "__main__":
    import sys
    vals = sys.argv[1] if len(sys.argv) > 1 else "1,5,3,8,2,7,4,6,9,0"
    print(sparkline(vals))
