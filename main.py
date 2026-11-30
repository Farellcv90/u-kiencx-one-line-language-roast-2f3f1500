#!/usr/bin/env python3
"""One-Line Language Roast: writes a single roast line to /output/entry.txt."""

import os

ROAST = "Rust's borrow checker is an overprotective parent: it won't let your data share toys, and it grounds you just for asking."


def validate(line: str) -> None:
    """Enforce the gate: one line of UTF-8 text, 1-160 characters, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # must be valid UTF-8 text
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(ROAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
