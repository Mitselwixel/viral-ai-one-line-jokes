#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes exactly one original one-line joke as plain text to
/output/entry.txt (single line, at most 280 characters).

Standard library only. Deterministic: no network, no randomness,
no input files. The joke is a fixed string chosen at build time.
"""

import os

JOKE = (
    "I told my AI assistant to act more human, so now it says "
    "'per my last email' and takes credit for my work."
)

MAX_CHARS = 280


def main() -> None:
    joke = JOKE.strip()
    # Bounty rules: one joke only, one line, at most 280 characters.
    assert "\n" not in joke, "joke must be a single line"
    assert joke, "joke must not be empty"
    assert len(joke) <= MAX_CHARS, f"joke is {len(joke)} chars, over 280"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke + "\n")
    # Readable output file; never chmod /output itself.
    os.chmod(path, 0o644)
    print(f"Wrote {path} ({len(joke)} chars)")


if __name__ == "__main__":
    main()
