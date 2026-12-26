#!/usr/bin/env python3
"""Turn a JSON export of reviews or posts into one text file each, plus index.csv.

Without --text, lists the fields found and writes nothing. Field names may be
dotted (review.text). Authors are never copied; emails, phones, @handles are masked.
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

COLUMNS = ["file", "platform", "rating", "date", "url"]
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
HANDLE = re.compile(r"(?<![\w/])(?:@\w[\w.]*\w|/?u/[\w-]+)")
PHONE = re.compile(r"(?<!\w)\+?\(?\d[\d\s().-]{7,}\d(?!\w)")


def mask(text):
    text = HANDLE.sub("[handle]", EMAIL.sub("[email]", text))
    return PHONE.sub(lambda m: "[phone]" if sum(c.isdigit() for c in m[0]) >= 9 else m[0], text)


def get(item, path):
    for key in path.split(".") if path else [""]:
        item = item.get(key) if isinstance(item, dict) else None
    return "" if item is None or isinstance(item, (dict, list)) else str(item).strip()


def lists(node, path=""):
    """Every non-empty list of objects in the document, with its dotted path."""
    if isinstance(node, dict):
        for k, v in node.items():
            yield from lists(v, f"{path}.{k}" if path else k)
    elif isinstance(node, list):
        rows = [x for x in node if isinstance(x, dict)]
        if rows:
            yield path, rows
        for x in rows:
            yield from lists(x, path + "[]")


def fields(item, prefix=""):
    for k, v in item.items():
        if isinstance(v, dict):
            yield from fields(v, f"{prefix}{k}.")
        elif not isinstance(v, list):
            yield prefix + k


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("json", type=Path)
    p.add_argument("--platform", required=True, help="short name, e.g. trustpilot")
    p.add_argument("--out", required=True, type=Path)
    for name in ("text", "rating", "date", "url"):
        p.add_argument(f"--{name}", help=f"field holding the {name}")
    args = p.parse_args()
    if not re.fullmatch(r"[a-z0-9-]+", args.platform):
        sys.exit("error: --platform takes lowercase letters, digits and hyphens")
    try:
        found = list(lists(json.loads(args.json.read_text(encoding="utf-8-sig"))))
    except (OSError, ValueError) as e:
        sys.exit(f"error: cannot read {args.json}: {e}")
    if not found:
        sys.exit("error: no list of items in this file")
    if not args.text:
        for path, rows in found:
            print(f"{path or '(top level)'}: {len(rows)} items; fields: {', '.join(sorted(set(fields(rows[0]))))}")
        return
    rows = max((r for _, r in found), key=lambda r: sum(bool(get(x, args.text)) for x in r))
    if not any(get(x, args.text) for x in rows):
        sys.exit(f"error: no item has text in '{args.text}'; run without --text to list the fields")
    for name in ("rating", "date", "url"):
        field = getattr(args, name)
        if field and not any(get(x, field) for x in rows):
            print(f"warning: no item has a value in '{field}' (--{name})", file=sys.stderr)

    args.out.mkdir(parents=True, exist_ok=True)
    index = args.out / "index.csv"
    is_new = not index.exists()
    written = empty = repeats = 0
    with index.open("a", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        if is_new:
            out.writerow(COLUMNS)
        for item in rows:
            text = mask(get(item, args.text))
            if not text:
                empty += 1
                continue
            key = hashlib.sha256(" ".join(text.lower().split()).encode()).hexdigest()[:12]
            path = args.out / f"{args.platform}-{key}.txt"
            if path.exists():
                repeats += 1
                continue
            path.write_text(text + "\n", encoding="utf-8")
            out.writerow([path.name, args.platform, *(get(item, c) for c in (args.rating, args.date, args.url))])
            written += 1
    print(f"{written} written, {repeats} repeats skipped, {empty} without text")


if __name__ == "__main__":
    main()
