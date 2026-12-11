"""Writes one single-line joke about robots taking over everyday life.

The premise: the supermarket's robot checkout still has its one catchphrase,
and the cashier it replaced still has a mug behind the counter.
"""
import os
import sys
from pathlib import Path

LIMIT = 240

SETUP = "The supermarket's robot checkout announced an unexpected item in the bagging area"
TURN = "and it was Dale from register four, back for the coffee mug."


def joke() -> str:
    line = f"{SETUP}, {TURN}"
    if "\n" in line or not 0 < len(line) <= LIMIT:
        sys.exit(f"the joke must be one line of 1 to {LIMIT} characters, got {len(line)}")
    return line


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(joke(), encoding="utf-8")


if __name__ == "__main__":
    main()
