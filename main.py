#!/usr/bin/env python3
"""Emit the Works on My Machine excuse for the make.fun harness.

A straight-faced confession: the short README was not laziness alone,
it was the only version that did not itemise the local setup.
The line is checked against the 280-character, one-line gate.
"""

import os
import sys

TEXT = (
    "I kept the README to 'works on my machine' because 'needs three "
    "uncommitted fixes, one mystery .env, and a database named final_FINAL' "
    "felt less like documentation and more like a confession."
)
LIMIT = 280


def validate(text):
    """Return every way the excuse could fail the gate."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters exceeds {LIMIT}")
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("entry must be exactly one line")
    if "  " in text:
        problems.append("double space inside the line")
    if "works on my machine" not in text:
        problems.append("excuse must name the README claim")
    return problems


def destination():
    """Harness output when mounted, otherwise a folder beside the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = validate(TEXT)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {len(TEXT)} characters to {path}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
