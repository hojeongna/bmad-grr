#!/usr/bin/env python3
"""Check that every canon path in a story's Canon Map is inside the canon sources.

Usage:
    python3 check-canon-map.py <story.md> --source app/self_leader --source docs/code-examples.md

Prints CANON_MAP: ok | failed. Exit 0 = ok, 1 = failed.
Only paths are checked, not whether the code really follows the canon.
"""

import argparse
import posixpath
import re
import sys
from pathlib import Path

NONE_MARK = "없음"
PATH_WITH_LINE = re.compile(r"([^\s`,;()<>|]+):\d+")


def split_row(line: str) -> list[str]:
    """Split a table row on pipes, ignoring escaped pipes and pipes inside backticks."""
    cells, cell, in_code, prev = [], "", False, ""
    for ch in line.strip().strip("|"):
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code and prev != "\\":
            cells.append(cell.strip())
            cell = ""
        else:
            cell += ch
        prev = ch
    return [*cells, cell.strip()]


def canon_rows(text: str) -> list[tuple[int, str, str]]:
    """(line number, changed code, canon cell) for every row of every Canon Map table."""
    rows, canon_col = [], None
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip().startswith("|"):
            canon_col = None
            continue
        cells = split_row(line)
        if canon_col is None:
            # -1 = some other table
            canon_col = next((i for i, c in enumerate(cells) if c.startswith("정본 path")), -1)
        elif canon_col >= 0 and not all(set(c) <= set("-: ") for c in cells):
            rows.append((number, cells[0], cells[canon_col] if canon_col < len(cells) else ""))
    return rows


def is_inside(path: str, sources: list[str]) -> bool:
    path = posixpath.normpath(path)
    return any(path == s or path.startswith(s + "/") for s in sources)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("story", type=Path)
    parser.add_argument("--source", action="append", required=True)
    args = parser.parse_args()

    sources = [posixpath.normpath(s) for s in args.source]
    rows = canon_rows(args.story.read_text(encoding="utf-8"))
    problems, no_canon = [], []
    for number, code, canon in rows:
        if canon.strip("`* ").startswith(NONE_MARK):
            no_canon.append(f"line {number}: {code}")
            continue
        paths = PATH_WITH_LINE.findall(canon)
        if not paths:
            problems.append(f"line {number}: {code} — no canon path:line")
        problems += [
            f"line {number}: {code} — {p} is outside the canon sources" for p in paths if not is_inside(p, sources)
        ]
    if not rows:
        problems.append("no Canon Map rows found")

    print(f"CANON_MAP: {'failed' if problems else 'ok'} ({len(rows)} rows, {len(no_canon)} without canon)")
    print(f"sources: {', '.join(sources)}")
    for problem in problems:
        print(f"  FAIL {problem}")
    for row in no_canon:
        print(f"  NO CANON {row}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
