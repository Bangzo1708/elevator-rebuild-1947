#!/usr/bin/env python3
"""Elevator excuse entry.

The line is built around one specific grudge rather than a generic
complaint: a named floor, the passenger waiting there, the way he
presses the call button, and the smell the car refuses to carry
again. The refusal lands in the final clause so the punchline
arrives late, after the concrete image has been set up.
"""

import os
import sys

# First person, one line, no wrapping quotes, no title.
LINE = (
    "I stopped between 6 and 7 because the man on 7 presses my call "
    "button with his elbow, tuna sandwich in both hands, and I refuse "
    "to smell like his lunch again."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def check_line(text):
    """Return a list of problems with the entry line, empty if clean."""
    problems = []
    if not text.strip():
        problems.append("line is empty")
    if "\n" in text or "\r" in text:
        problems.append("line contains a newline")
    if len(text) > MAX_CHARS:
        problems.append("line is %d chars, over %d" % (len(text), MAX_CHARS))
    if text != text.strip():
        problems.append("line has leading or trailing whitespace")
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        problems.append("line is wrapped in quotation marks")
    if not text.startswith("I "):
        problems.append("line does not open in the elevator's first person")
    return problems


def output_path():
    """Grader path by default; an env override only helps local runs."""
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def main():
    problems = check_line(LINE)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1

    # Write only the file itself. The output directory is provided by
    # the grader and must not be created, removed, or re-permissioned.
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
