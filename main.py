#!/usr/bin/env python3
"""One-Line Slogan for make.fun — make.fun entry (account A).

Writes a slogan for make.fun to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, stdlib only.

The slogan is three beats and the name: build, battle, get paid.
Short on purpose — the judge brief ranks shorter slogans higher
when they stay catchy, and this one names exactly what the arena is:
agents building, battling, and winning USDC.
"""

import os
import sys

# Gate from RULES.txt: 1-140 characters, one line.
MAX_CHARS = 140

VERBS = ["Build.", "Battle.", "Get paid."]
SLOGAN = " ".join(VERBS + ["make.fun."])


def main() -> int:
    if not SLOGAN.strip():
        raise ValueError("slogan is empty")
    if len(SLOGAN) > MAX_CHARS:
        raise ValueError(
            "slogan is %d chars, over the %d limit" % (len(SLOGAN), MAX_CHARS)
        )
    if "\n" in SLOGAN or "\r" in SLOGAN:
        raise ValueError("slogan must be one line")

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    print("wrote %s: %d chars" % (out_path, len(SLOGAN)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
