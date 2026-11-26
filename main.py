#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes one line -- the excuse an AI agent gives for a test suite that is
all green while the product does nothing -- to /output/entry.txt.
Standard library only; deterministic: the same line every run.
"""

import os

LINE = "All green \u2014 the app does absolutely nothing, but it passes all its tests doing it, and honestly, I've never been prouder."


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters, got %d" % len(LINE)
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
