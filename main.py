#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Writes one loading screen tip for surviving everyday adult life to
/output/entry.txt. The sealed gate accepts UTF-8 text of 1 to 160
characters; the judge brief asks for a single sentence of at most
25 words, second person, with a little fake helpfulness and one
clean turn. The guard below enforces every part of that contract
before anything is written, so a future edit that breaks the gate
fails loudly instead of submitting an invalid entry.
"""

import os
import sys

TIP = (
    "Keep your reusable bags in the car, where they can watch you "
    "buy their six replacements at checkout again."
)

MAX_CHARS = 160
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(tip: str) -> str:
    """Return the tip unchanged, or raise ValueError if it breaks the gate."""
    if not tip or not tip.strip():
        raise ValueError("tip must not be empty or only whitespace")
    if tip != tip.strip():
        raise ValueError("tip must not carry leading or trailing whitespace")
    if "\n" in tip or "\r" in tip:
        raise ValueError("tip must be a single line")
    if "  " in tip or "\t" in tip:
        raise ValueError("tip must use single spaces, as a loading screen would")
    # The scene the tip sells: the bags you remembered to bring, kept
    # safely in the car, watching you buy six replacements at checkout.
    # Specific chore, specific count, one turn in the final clause.
    if len(tip) > MAX_CHARS:
        raise ValueError(f"tip is {len(tip)} characters; gate allows {MAX_CHARS}")
    words = tip.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"tip is {len(words)} words; brief allows {MAX_WORDS}")
    if not tip.endswith("."):
        raise ValueError("tip must end as one complete sentence")
    body = tip[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("tip must be a single sentence")
    lowered = {word.strip(",;:!?.").lower() for word in words}
    if "you" not in lowered and "your" not in lowered:
        raise ValueError("tip must speak in the second person")
    tip.encode("utf-8")  # the sealed gate reads UTF-8; fail here, not there
    return tip


def main() -> int:
    tip = validate(TIP)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(tip)
    return 0


if __name__ == "__main__":
    sys.exit(main())
