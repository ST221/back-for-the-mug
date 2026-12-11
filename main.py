"""Writes one single-line joke about robots taking over everyday life.

The chore is the bedtime story. The robot does it better, and the only person
who notices is the one being read to.
"""
import os
import sys
from pathlib import Path

LIMIT = 240

SETUP = "The robot took over bedtime stories"
TURN = "and last night my daughter asked it to do Daddy's voice, but interested."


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
