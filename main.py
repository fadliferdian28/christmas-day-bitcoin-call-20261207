import os

ENTRY = (
    "Bitcoin sits at $48,313 on 7 December, up 9.2% in a day after a brutal "
    "flush: a 26% two-day drop from $53,677 to $40,833 on 5-6 December washed "
    "out leveraged longs, and $535.7M left spot ETFs. The bounce is real but "
    "the damage is fresh, so the next 18 days favour a grind, not a straight "
    "line. Three drivers decide it: whether ETF flows reverse after that "
    "outflow, whether the $40,833 low holds as the flush bottom, and whether "
    "thin year-end liquidity amplifies moves either way. My call: Bitcoin "
    "closes Christmas Day at $52,000, range $46,000-$56,000, confidence 55%. "
    "Wrong if BTC closes a day below $43,300 - that breaks the bounce and "
    "reopens the low."
)


def main():
    # One file, one write, no staging: the grader reads entry.txt directly.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()
