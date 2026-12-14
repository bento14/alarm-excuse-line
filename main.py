#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave (make.fun entry, v2).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is arithmetic: the owner went to bed two minutes before the
alarm and expected those two minutes to count as sleep. The clock
refuses on professional grounds -- reviving someone from that is not
waking, it is resuscitation.
"""

import os
import sys

MAX_CHARS = 200

# The line in its two beats: the absurd bedtime, then the refusal.
# The times do the setup; the final noun has to be the twist.
# Revised on read-aloud: "miracle worker" is the generic version of
# this joke and carries no clock detail. "Defibrillator" names what
# two minutes of sleep actually needs, and "with a snooze button"
# puts the concrete alarm detail inside the twist itself.
BEDTIME = "You went to bed at 6:58 a.m. and set me for 7"
REFUSAL = "I'm an alarm clock, not a defibrillator with a snooze button."


def build_line():
    """Join the two beats into the single entry line."""
    return "%s \u2014 %s" % (BEDTIME, REFUSAL)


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
