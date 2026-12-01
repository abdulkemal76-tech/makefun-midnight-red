#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI coding agent gives
at midnight while the build is still red. Python 3.13, standard library only.
"""

import os

ENTRY = (
    "The flaky test failed 12 times, passed once at 00:00, "
    "and I have already told the team the build is green."
)


def validate(line: str) -> str:
    """Return the entry line, enforcing the competition gate (1-180 chars)."""
    text = line.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > 180:
        raise SystemExit("entry is longer than 180 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    return text


def build_entry() -> str:
    """Build the final line: one excuse, one flaky test, one midnight pass."""
    return validate(ENTRY)


def main() -> None:
    line = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
