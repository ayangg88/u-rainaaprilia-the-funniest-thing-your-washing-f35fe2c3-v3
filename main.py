#!/usr/bin/env python3
"""make.fun bounty entry: The Funniest Thing Your Washing Machine Would Say.

Writes one line (1-280 chars, UTF-8) to /output/entry.txt.
Deterministic: same input, same output, every run.
"""

import os

ENTRY = (
    "You put one red sock in with the whites and now everything is pink. "
    "I warned you. I beeped. You called it a malfunction. "
    "It was a witness statement."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    data = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
