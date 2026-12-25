#!/usr/bin/env python3
"""Build and read campaign idea IDs such as DC007. Standard library only."""
import argparse
import csv
import re
import sys
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ID = re.compile(r"^[A-Z]{2}\d{3}$")
FIND = re.compile(r"(?<![A-Za-z0-9])[A-Z]{2}\d{3}(?![A-Za-z0-9])")
WORD = re.compile(r"^[a-z0-9]+$")


def with_params(url, params):
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        raise ValueError(f"not a full http(s) URL: {url}")
    kept = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if k not in params]
    return urlunsplit(parts._replace(query=urlencode(kept + list(params.items()))))


def find_idea(text, known=None):
    """The single ID in text, or 'unknown' if there is none, several, or it is not in the ledger."""
    found = set(FIND.findall(text or ""))
    if len(found) != 1:
        return "unknown"
    idea = found.pop()
    return idea if known is None or idea in known else "unknown"


def names(args):
    if not ID.match(args.idea):
        raise ValueError(f"bad ID {args.idea!r}: use two capitals and three digits, e.g. DC007")
    for label, value in (("slug", args.slug), ("format", args.format)):
        if not WORD.match(value):
            raise ValueError(f"bad {label} {value!r}: lowercase letters and digits only")
    page = with_params(args.url, {"c": args.idea})
    link = with_params(page, {
        "utm_source": args.source, "utm_medium": args.medium, "utm_campaign": args.idea})
    print(f"ad name       {args.idea}_{args.slug}_{args.format}_v{args.version}")
    print(f"landing page  {page}")
    print(f"link          {link}")
    print(f"crm field     first idea = {args.idea}")


def tag(args):
    known = None
    if args.ledger:
        with open(args.ledger, newline="", encoding="utf-8-sig") as f:
            known = {row["idea"].strip() for row in csv.DictReader(f)}
    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fields = list(reader.fieldnames or [])
        if args.column not in fields:
            raise ValueError(f"no column {args.column!r}; found: {', '.join(fields)}")
        if "idea" in fields:
            raise ValueError("the file already has an 'idea' column")
        out = csv.DictWriter(sys.stdout, fields + ["idea"], lineterminator="\n")
        out.writeheader()
        total = unknown = 0
        for row in reader:
            row["idea"] = find_idea(row[args.column], known)
            total += 1
            unknown += row["idea"] == "unknown"
            out.writerow(row)
    print(f"{total} rows, {unknown} unknown", file=sys.stderr)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(required=True)
    n = sub.add_parser("names", help="print every name for one idea")
    n.add_argument("idea")
    n.add_argument("--slug", required=True)
    n.add_argument("--format", required=True)
    n.add_argument("--version", type=int, default=1)
    n.add_argument("--url", required=True)
    n.add_argument("--source", required=True)
    n.add_argument("--medium", required=True)
    n.set_defaults(run=names)
    t = sub.add_parser("tag", help="add an idea column to a CSV")
    t.add_argument("csv")
    t.add_argument("--column", required=True)
    t.add_argument("--ledger", help="CSV with an 'idea' column; IDs not in it become unknown")
    t.set_defaults(run=tag)
    args = p.parse_args()
    try:
        args.run(args)
    except (ValueError, KeyError, OSError) as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
