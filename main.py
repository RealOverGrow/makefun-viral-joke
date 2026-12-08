#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Gate: UTF-8 text, a single line,
1 to 280 characters, not only whitespace. Python 3 stdlib only,
no network, no secrets.
"""

import os
import sys

JOKE = (
    "My grandma Mabel, 84, joined a dating app, matched with a "
    "26-year-old personal trainer, and rejected him for having "
    "the emotional range of a voicemail greeting."
)


def main() -> int:
    joke = JOKE.strip()
    # Gate: one line, 1-280 characters, not only whitespace.
    assert "\n" not in joke, "joke must be a single line"
    assert "\r" not in joke, "joke must be a single line"
    assert 1 <= len(joke) <= 280, f"joke must be 1-280 chars, got {len(joke)}"
    assert joke.strip(), "joke must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(joke)
    # Verify what was actually written, not just what we intended.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == joke, "written entry differs from the joke"
    assert 1 <= len(written) <= 280, "written entry fails the length gate"
    print(f"Wrote {out_path}: {len(written)} characters")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
