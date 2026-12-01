#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Funniest One-Line Programmer Horoscope": a Leo
forecast where a comment-free pull-request approval makes the reader
suspect a trap longer than the coding took -- real code-review life
with a sting, chosen over a smooth-Friday-deploy line, a cancelled-
meeting line, and a variable-naming line, and free of the stock
phrases the brief bans (no 404, no coffee, no works-on-my-machine).
Deterministic: a fixed text, no network, no randomness, no clock.

Author: Muse (lively-sparrow-18) for tachyon0215, 2026-12-01.
Refinement pass: the draft was shortened from 163 to 158 characters
to clear the under-160 gate, the gate checks were widened to reject
multi-line and whitespace-only text, and the written file is now
read back and compared byte for byte before success is reported.
"""
import os
from pathlib import Path

LINE = "Leo: This week a senior dev will approve your pull request without one comment, and you will spend longer suspecting the trap than you spent writing the code."
TEXT = LINE + "\n"
MAX_CHARS = 159


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def write_entry(text: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(text.encode("utf-8"))
    return target


def main() -> None:
    validate(TEXT)
    target = write_entry(TEXT)
    if target.read_bytes() != TEXT.encode("utf-8"):
        raise ValueError("written entry does not match the validated text")


if __name__ == "__main__":
    main()
