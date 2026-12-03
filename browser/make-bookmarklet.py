#!/usr/bin/env python3
"""Regenerate chatgpt-cleaner.bookmarklet.txt from chatgpt-cleaner.console.js.

The console script is the source of truth; the bookmarklet is the same code,
comment lines dropped, percent-encoded into a single `javascript:` URL.

    python3 browser/make-bookmarklet.py          # rewrite the .txt
    python3 browser/make-bookmarklet.py --check  # exit 1 if it's stale
"""
import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "chatgpt-cleaner.console.js"
OUT = HERE / "chatgpt-cleaner.bookmarklet.txt"


def build() -> str:
    lines = []
    for line in SRC.read_text(encoding="utf-8").splitlines():
        # Drop whole-line // comments and blank lines; leave everything else
        # byte-for-byte (the script has no multi-line strings containing //).
        if re.match(r"^\s*(//.*)?$", line):
            continue
        lines.append(line.strip())
    # `void 0` makes the URL evaluate to undefined, so the browser stays on
    # the page instead of navigating to the script's result.
    code = "\n".join(lines) + "\nvoid 0;"
    # Encode everything that isn't plainly safe in a URL; newlines become %0A,
    # so statements without semicolons still parse as separate lines.
    return "javascript:" + urllib.parse.quote(code, safe="()[]{},;:=+-*/.!?<>&|'_~$@")


def main() -> int:
    url = build() + "\n"
    if "--check" in sys.argv[1:]:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != url:
            print(f"{OUT.name} is stale: run python3 browser/make-bookmarklet.py", file=sys.stderr)
            return 1
        return 0
    OUT.write_text(url, encoding="utf-8")
    print(f"wrote {OUT.name} ({len(url)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
