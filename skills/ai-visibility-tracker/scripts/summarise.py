#!/usr/bin/env python3
"""Summarise AI answer logs: share of answers naming us, rivals named, sites cited.

CSV columns: date (YYYY-MM-DD), assistant, question_id, named (1/0),
named_instead and cited_sites (lists separated by ';').
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from datetime import date

NEEDED = {"date", "assistant", "question_id", "named", "named_instead", "cited_sites"}


def items(cell):
    return {x.strip() for x in (cell or "").split(";") if x.strip()}


def share(pair):
    named, total = pair
    return f"{named / total:4.0%}  ({named} of {total})"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--top", type=int, default=10)
    args = p.parse_args()

    by_date = defaultdict(lambda: [0, 0])
    by_assistant = defaultdict(lambda: [0, 0])
    rivals, sites, sites_without_us = Counter(), Counter(), Counter()
    try:
        with open(args.csv, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = NEEDED - set(reader.fieldnames or [])
            if missing:
                sys.exit(f"error: missing columns: {', '.join(sorted(missing))}")
            for n, row in enumerate(reader, 2):
                if row["named"] not in ("0", "1"):
                    sys.exit(f"error: line {n}: named must be 1 or 0, got {row['named']!r}")
                try:
                    day = date.fromisoformat(row["date"])
                except ValueError:
                    sys.exit(f"error: line {n}: bad date {row['date']!r}")
                named = int(row["named"])
                for bucket in (by_date[day], by_assistant[row["assistant"]]):
                    bucket[0] += named
                    bucket[1] += 1
                rivals.update(items(row["named_instead"]))
                cited = {s.lower() for s in items(row["cited_sites"])}
                sites.update(cited)
                if not named:
                    sites_without_us.update(cited)
    except OSError as e:
        sys.exit(f"error: {e}")
    if not by_date:
        sys.exit("error: no rows")

    print("Named, by run")
    for day in sorted(by_date):
        print(f"  {day}  {share(by_date[day])}")
    if len(by_date) < 4:
        print("  Fewer than four runs: too early to call a trend.")
    print("\nNamed, by assistant")
    for name in sorted(by_assistant):
        print(f"  {name:<14}{share(by_assistant[name])}")
    print("\nNamed instead of us")
    for name, n in rivals.most_common(args.top):
        print(f"  {n:>4}  {name}")
    print("\nSites cited (answers without us / all answers)")
    for name, n in sorted(sites.items(), key=lambda x: (-sites_without_us[x[0]], -x[1], x[0]))[:args.top]:
        print(f"  {sites_without_us[name]:>4} / {n:<4} {name}")


if __name__ == "__main__":
    main()
