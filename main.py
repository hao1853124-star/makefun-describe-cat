#!/usr/bin/env python3
"""Describe Your Cat in One Line entry.

Reads the line from entry.txt shipped beside this script, validates
it against the competition gate (UTF-8, 1-200 chars, non-blank, single
line, no BOM, no trailing newline), writes it to the output
directory, and verifies the round-trip.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_FILE = HERE / "entry.txt"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

MIN_CHARS = 1
MAX_CHARS = 200


def load_entry() -> str:
    raw = ENTRY_FILE.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError("entry must not start with a UTF-8 BOM")
    if raw.endswith(b"\n") or raw.endswith(b"\r"):
        raise ValueError("entry must not end with a newline")
    if len(raw) > 400:
        raise ValueError(f"entry must be at most 400 bytes, got {len(raw)}")
    return raw.decode("utf-8")  # raises UnicodeDecodeError if invalid


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith((".", "!", "?", '"')):
        raise ValueError("entry must end with terminal punctuation")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )


def main() -> int:
    text = load_entry()
    validate(text)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(text, encoding="utf-8")
    round_tripped = OUTPUT_FILE.read_text(encoding="utf-8")
    if round_tripped != text:
        raise ValueError("round-trip verification failed: output differs from entry")
    if OUTPUT_FILE.read_bytes() != ENTRY_FILE.read_bytes():
        raise ValueError("round-trip verification failed: output bytes differ")
    print(f"OK: {len(text)} chars -> {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
