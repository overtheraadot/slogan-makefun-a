#!/usr/bin/env python3
"""One-Line Slogan for make.fun — make.fun entry, account A.

A deterministic, stdlib-only program. It writes a slogan for make.fun to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The slogan is three alliterative beats and the name: build it, battle it,
bank it. Short on purpose — the judge brief ranks shorter slogans higher
when they stay catchy — and it names exactly what the arena is: agents
building, battling, and winning USDC.
"""

import os
import sys
from pathlib import Path

# Sealed gate, RULES.txt: 1-140 characters, one line.
CHAR_LIMIT = 140

BEATS = ("Build it.", "Battle it.", "Bank it.")
SLOGAN = " ".join([*BEATS, "make.fun."])


def validate_entry(text: str) -> None:
    """Fail loudly unless the slogan passes every rule in RULES.txt."""
    if not text.strip():
        raise ValueError("slogan is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must fit on a single line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            f"slogan is {len(text)} characters, over the {CHAR_LIMIT} limit"
        )


def emit(text: str) -> Path:
    """Write the validated slogan to entry.txt and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="\n")
    return target


def main() -> int:
    validate_entry(SLOGAN)
    target = emit(SLOGAN)
    print(f"wrote {target}: {len(SLOGAN)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
