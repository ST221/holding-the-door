"""Writes one excuse for being late to entry.txt.

A small courtesy with no polite way out. One held door, then a number big
enough to explain the whole morning, and a thank-you that never ends.
"""

import os
from pathlib import Path

MAX_CHARS = 200

EXCUSE = (
    "Sorry I'm late, I held the door for one marathon runner, "
    "and 29,999 more said thank you."
)
PUNCHLINE = "thank you."


def problems(line: str) -> list[str]:
    """Lists what would disqualify the excuse; empty means it may be entered."""
    found = []
    if len(line) > MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line.splitlines() != [line]:
        found.append("the excuse must be one line")
    if not line.endswith(PUNCHLINE):
        found.append("the punchline comes last")
    return found


def main() -> None:
    found = problems(EXCUSE)
    if found:
        raise SystemExit("excuse refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
