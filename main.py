#!/usr/bin/env python3
"""Write a one-line sick-day excuse to /output/entry.txt.

The excuse is a single line, under 200 characters, in the voice of a
real text message to a boss: a smart lock has decided its owner is an
intruder, and the negotiation is not going well. The twist lands on the
last two words, and every word before it sets up a reason a boss could
half believe.
"""
import os

EXCUSE = (
    "My smart lock flagged me as an intruder and won't let me out of "
    "my own flat. I've been negotiating with it since 6 AM and it's winning."
)

MAX_CHARS = 200
ENTRY_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the excuse unchanged, or fail loudly if it breaks the gate."""
    text = text.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"excuse must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")
    if not text:
        raise SystemExit("excuse must not be only whitespace")
    if any(ord(ch) < 0x20 and ch != "\t" for ch in text):
        raise SystemExit("excuse must not contain control characters")
    return text


def main() -> None:
    text = validate(EXCUSE)
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
