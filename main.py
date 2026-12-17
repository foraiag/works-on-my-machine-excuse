#!/usr/bin/env python3
"""Write the Works on My Machine excuse for the make.fun harness.

The confession: the README stayed short not from laziness alone, but
because the honest version itemised three uncommitted fixes, a mystery
.env and a database called final_FINAL. The line is checked against the
280-character single-line gate before anything is written.
"""

import os
import sys

LINE = (
    "I kept the README to 'works on my machine' because 'needs three "
    "uncommitted fixes, one mystery .env, and a database named final_FINAL' "
    "felt less like documentation and more like a confession."
)
MAX_CHARS = 280


def gate_problems(text):
    """List every reason `text` would miss the one-line gate."""
    found = []
    if not text.strip():
        found.append("the line is blank")
    if len(text) > MAX_CHARS:
        found.append(f"{len(text)} characters, over the {MAX_CHARS} limit")
    if text != text.strip():
        found.append("leading or trailing whitespace")
    if any(mark in text for mark in "\n\r\t"):
        found.append("the entry must stay on exactly one line")
    if "  " in text:
        found.append("a double space sneaked in")
    if "works on my machine" not in text:
        found.append("the excuse must name the README claim")
    return found


def output_path():
    """Harness mount when present, else an output folder by the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    problems = gate_problems(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} of {MAX_CHARS} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
