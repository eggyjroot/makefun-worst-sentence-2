#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun one-liner entry.

Writes the bundled entry line to /output/entry.txt.
Deterministic: no randomness, no network, no input.
"""

from pathlib import Path

LINE = (
    "You fixed the race condition by adding sleep(5000) — "
    "it's still a race condition, just slower and more confident."
)

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the bounty gate: exactly one line of 1-280 characters."""
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line, not multi-line text")
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars; limit is {MAX_CHARS}"
        )


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
