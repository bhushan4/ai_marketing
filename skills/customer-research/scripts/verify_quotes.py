#!/usr/bin/env python3
"""Check that every quote in a CSV appears word for word in the file it cites.

The CSV needs `quote` and `file` columns; `file` is relative to --sources.
Only whitespace and curly quotes/dashes are normalised. Exits 1 if any quote fails.
"""
import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

PLAIN = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                       "\u2013": "-", "\u2014": "-", "\u00a0": " "})


def norm(text):
    return " ".join(text.translate(PLAIN).split())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--sources", required=True, type=Path)
    p.add_argument("--max-share", type=float, default=0.3,
                   help="warn when one file supplies more than this share (default 0.3)")
    args = p.parse_args()

    root = args.sources.resolve()
    if not root.is_dir():
        sys.exit(f"error: {args.sources} is not a folder")
    try:
        with open(args.csv, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
    except OSError as e:
        sys.exit(f"error: {e}")
    if not rows:
        sys.exit("error: no quotes in the CSV")
    if not {"quote", "file"} <= rows[0].keys():
        sys.exit("error: the CSV needs 'quote' and 'file' columns")

    cache, failures, good = {}, [], Counter()
    for line, row in enumerate(rows, 1):
        quote, name = norm(row["quote"] or ""), (row["file"] or "").strip()
        path = (root / name).resolve()
        if not quote:
            failures.append((line, "empty quote", name))
        elif not path.is_relative_to(root) or not path.is_file():
            failures.append((line, "source file not found", name))
        else:
            if path not in cache:
                cache[path] = norm(path.read_text(encoding="utf-8", errors="replace"))
            if quote in cache[path]:
                good[name] += 1
            else:
                failures.append((line, "not in source word for word", f"{name}: {quote[:70]}"))

    for line, why, detail in failures:
        print(f"FAIL quote {line}: {why} ({detail})")
    total = sum(good.values())
    print(f"{total} of {len(rows)} quotes verified across {len(good)} files")
    if total >= 5:
        for name, n in good.most_common():
            if n / total > args.max_share:
                print(f"WARN {name} supplies {n} of {total} quotes; look for the same point elsewhere")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
