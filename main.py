#!/usr/bin/env python3
"""Write one original one-line excuse for being late.

Deterministic and offline: the same bytes are written on every run.
The gate requires UTF-8 text of 1-120 characters, exactly one line,
not only whitespace, at /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Sorry, my toddler hid my keys in her toy oven, then charged me "
    "three biscuits and a story to get them back."
)
OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Enforce the gate locally so a bad edit fails before writing."""
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    text = validate(ENTRY) + "\n"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: a reader never sees a half-written entry.
    tmp = OUTPUT.with_suffix(".txt.tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(OUTPUT)


if __name__ == "__main__":
    main()
