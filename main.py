#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes a single line (the funniest excuse for skipping the gym today)
to /output/entry.txt. Python 3 standard library only, deterministic,
no network access.
"""

import os
import sys

ENTRY = (
    "I bent down to tie my gym shoes this morning, "
    "my back made a sound like a bag of chips, "
    "and we both agreed to stay home."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    """Pre-write gate checks: one non-blank line, 1-200 characters."""
    if not isinstance(line, str):
        sys.exit("error: entry is not a string")
    if not line or not line.strip():
        sys.exit("error: entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("error: entry must be a single line")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(line)} chars, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} range"
        )
    # The file must decode as UTF-8; reject anything that cannot round-trip.
    line.encode("utf-8")


def verify() -> None:
    """Read-back verification: the file must contain exactly the entry
    line plus one trailing newline, nothing more. Any mismatch is fatal."""
    try:
        with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
            content = handle.read()
    except OSError as exc:
        sys.exit(f"error: cannot read back {OUTPUT_PATH}: {exc}")
    expected = ENTRY + "\n"
    if content != expected:
        sys.exit(
            "error: read-back mismatch: "
            f"expected {expected!r}, got {content!r}"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    verify()
    print(f"wrote and verified {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
