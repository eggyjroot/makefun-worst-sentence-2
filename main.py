#!/usr/bin/env python3
"""Emit the Worst Sentence in a Code Review entry line.

Reads the bundled one-liner, verifies it fits the 280-character gate,
and writes it to /output/entry.txt. Deterministic, offline, and safe
to run repeatedly: every run writes the same bytes.
"""
from pathlib import Path

LIMIT = 280


def read_entry() -> str:
    root = Path(__file__).resolve().parent
    line = (root / "entry.txt").read_text(encoding="utf-8").strip()
    if len(line) == 0:
        raise SystemExit("entry.txt must not be empty")
    if len(line) > LIMIT:
        raise SystemExit(f"line has {len(line)} chars; gate allows {LIMIT}")
    return line


def main() -> None:
    line = read_entry()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
