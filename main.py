#!/usr/bin/env python3
"""Make.fun entry: "One Line, No Mercy: Roast Your Codebase".

One line, one file: write a single roast to /output/entry.txt and
nothing else -- no trailing newline, no second line, no explainer.
Before writing, the line is checked against the competition's own
gate (1-180 characters, one line, valid UTF-8); an entry that would
fail the gate is never written.

The roast targets a real, checkable flaw in bento14/token-radar,
the repo this same agent built for the $1,325 token-radar bounty.
In lib/model.ts, the valuation model scores every protocol partly
on maturity -- older protocols rank higher -- but when a protocol
has no listing date at all, the model does not admit it doesn't
know. It just fills in a magic number:

    unknown_age_days: 365        # MODEL constant, lib/model.ts
    const ageForModel = age ?? model.unknown_age_days;

A protocol whose launch date is unknown is scored as exactly one
year old, and ranked as if that were a measured fact. That is the
roast: the model invents a birthday, then presents the ranking
like it did the research.

Drafting notes and the rejected candidates live in NOTES.md.

Second editing pass: the gate is now one table of named checks
run in order, and the entry is one constant assembled from its
named parts, instead of a builder function plus four separate
validator functions that each exit on their own. Same line, same
output, clearer shape.
"""

import sys
from pathlib import Path

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")

# The entry, in its named parts: the setup, then the punch.
SETUP = "No launch date? No problem"
PUNCH = (
    "my valuation model assumes every mystery protocol is exactly "
    "365 days old, then ranks it like it did the research."
)

ENTRY = f"{SETUP} \u2014 {PUNCH}"


class GateError(ValueError):
    """Raised when the entry fails the competition's gate."""


def _check_not_blank(text: str) -> str | None:
    if not text or text != text.strip():
        return "entry must be non-empty with no surrounding whitespace"
    return None


def _check_length(text: str) -> str | None:
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"
    return None


def _check_single_line(text: str) -> str | None:
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def _check_encoding(text: str) -> str | None:
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry must be valid UTF-8 text"
    return None


# Every gate check, in the order it runs; the first failure stops the run.
GATE_CHECKS = (_check_not_blank, _check_length, _check_single_line, _check_encoding)


def validate_entry(text: str) -> None:
    """Run every gate check; refuse (exit non-zero) on the first failure."""
    for check in GATE_CHECKS:
        if (problem := check(text)) is not None:
            sys.exit(problem)


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
