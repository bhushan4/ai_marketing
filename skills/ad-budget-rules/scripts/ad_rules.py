#!/usr/bin/env python3
"""Recommend wait / pause / keep / ask-for-budget for each ad. Read-only.

CSV columns: ad_name, spend, signups (lifetime totals per ad).
"""
import argparse
import csv
import math
import sys


def decide(spend, signups, target):
    cost = spend / signups if signups else None
    if signups >= 10 and cost < target:
        return "ASK FOR BUDGET", "10+ signups below target"
    if spend < 3 * target:
        return "WAIT", "spent under 3x target"
    if not signups:
        return "PAUSE", "spent 3x target, no signups"
    if cost > 2 * target:
        return "PAUSE", "cost above 2x target"
    return "KEEP", "no rule fired; look again"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--target", type=float, required=True, help="target cost per signup")
    args = p.parse_args()
    if not (math.isfinite(args.target) and args.target > 0):
        sys.exit("error: --target must be a positive number")

    rows = []
    try:
        with open(args.csv, newline="", encoding="utf-8-sig") as f:
            for n, row in enumerate(csv.DictReader(f), 2):
                try:
                    spend, signups = float(row["spend"]), int(row["signups"])
                    if not math.isfinite(spend) or spend < 0 or signups < 0:
                        raise ValueError("negative or not a number")
                    rows.append((row["ad_name"], spend, signups))
                except KeyError as e:
                    sys.exit(f"error: missing column {e}")
                except (TypeError, ValueError) as e:
                    sys.exit(f"error: line {n}: {e}")
    except OSError as e:
        sys.exit(f"error: {e}")
    if not rows:
        sys.exit("error: no ads in the CSV")

    width = max(len(r[0]) for r in rows)
    for name, spend, signups in sorted(rows, key=lambda r: -r[1]):
        action, why = decide(spend, signups, args.target)
        cost = f"{spend / signups:.2f}" if signups else "-"
        print(f"{name:<{width}}  spend {spend:>10.2f}  signups {signups:>4}  cost {cost:>8}  {action:<14}  {why}")


if __name__ == "__main__":
    main()
