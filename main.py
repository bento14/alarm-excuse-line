#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is a negotiation the owner does not remember having: the
clock rang, the owner answered in their sleep, and the clock treated
that mumble as a contract. The sting is the legal language applied to
a snooze — the smallest possible agreement, honoured like a treaty.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the ring, the mumble, the treaty.
# Revised on read-aloud: "without opening your eyes" is the visual
# "in your sleep" only implied, and "honored it" is the contract verb
# "treated that as" was reaching for.
RING = "I rang at 7"
MUMBLE = "you mumbled 'five more minutes' without opening your eyes"
TREATY = "so I honored it as a legally binding snooze."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s, %s, %s" % (RING, MUMBLE, TREATY)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
