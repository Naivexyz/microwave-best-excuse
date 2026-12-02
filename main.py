#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes the final one-line excuse to entry.txt (and /output/entry.txt
when that directory exists), then self-checks it:
single line, 1-280 chars, no URL, no leading/trailing whitespace,
exactly one sentence.
"""

import os
import sys

EXCUSE = "I spun the plate for 2 minutes and 30 seconds, and the food stayed cold — that's physics, not my department."

MAX_CHARS = 280


def self_check(text: str) -> None:
    assert isinstance(text, str) and text, "excuse must be non-empty"
    assert text == text.strip(), "leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1-280"
    assert "http" not in text.lower() and "www." not in text.lower(), "no links"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"


def main() -> None:
    self_check(EXCUSE)
    for path in ("entry.txt", "/output/entry.txt"):
        directory = os.path.dirname(path)
        if directory and not os.path.isdir(directory):
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")
        os.chmod(path, 0o644)
    print(f"OK: {len(EXCUSE)} chars")
    print(EXCUSE)


if __name__ == "__main__":
    main()
