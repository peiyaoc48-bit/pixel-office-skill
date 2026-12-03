#!/usr/bin/env python3
"""Fill assets/template.html with a data.json and write a standalone page.

Usage: build.py [data.json] [-o index.html]
"""
import argparse
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template.html"
PLACEHOLDER = "__OFFICE_DATA__"
STATUSES = {"wait", "go", "rest"}


def check(data):
    """Return a list of problems that would make the page wrong or empty."""
    if not isinstance(data, dict):
        return ["top level must be an object"]
    problems = []
    for key in ("zones", "workers", "quota", "events", "side", "done"):
        if not isinstance(data.get(key, []), list):
            problems.append(f"{key} must be a list")
    if problems:
        return problems
    zones = {z.get("id") for z in data.get("zones", [])}
    seen = set()
    for i, w in enumerate(data.get("workers", [])):
        where = f"workers[{i}]"
        if not w.get("id") or w["id"] in seen:
            problems.append(f"{where}: id is missing or duplicated")
        seen.add(w.get("id"))
        if w.get("status") not in STATUSES:
            problems.append(f"{where}: status must be one of wait / go / rest")
        if w.get("zone") not in zones:
            problems.append(f"{where}: zone {w.get('zone')!r} is not listed in zones")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("data", nargs="?", default="data.json")
    ap.add_argument("-o", "--out", help="output file (default: index.html next to data)")
    args = ap.parse_args()

    src = Path(args.data)
    try:
        data = json.loads(src.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"cannot read {src}: {e}")
    problems = check(data)
    if problems:
        sys.exit("data.json problems:\n  " + "\n  ".join(problems))

    # "<" is escaped so no string in the data can close the <script> block.
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    html = TEMPLATE.read_text(encoding="utf-8").replace(PLACEHOLDER, payload, 1)
    out = Path(args.out) if args.out else src.with_name("index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(out.resolve())


if __name__ == "__main__":
    main()
