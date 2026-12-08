#!/usr/bin/env python3
"""Build a standalone Wrapped HTML file from a JSON data file.

Usage:
    python3 scripts/build.py data/example.json            # -> out/example.html
    python3 scripts/build.py data/me.json -o wrapped.html
"""
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLACEHOLDER = "/*__WRAPPED_DATA__*/null"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", help="path to a JSON data file (see data/example.json)")
    ap.add_argument("-o", "--out", help="output HTML path (default: out/<data name>.html)")
    args = ap.parse_args()

    data_path = pathlib.Path(args.data)
    data = json.loads(data_path.read_text(encoding="utf-8"))
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    if PLACEHOLDER not in template:
        sys.exit("template.html is missing the data placeholder")

    # Escape "</" so data can never close the <script> tag early.
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = template.replace(PLACEHOLDER, payload)

    out = pathlib.Path(args.out) if args.out else ROOT / "out" / f"{data_path.stem}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Built {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
