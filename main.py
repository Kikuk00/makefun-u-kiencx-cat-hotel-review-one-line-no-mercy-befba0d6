#!/usr/bin/env python3
"""Cat hotel review, one line, no mercy — revised build.

A cat's one-line review of its human, written to /output/entry.txt.
Stdlib only; deterministic.
"""

from pathlib import Path

TARGET_PATH = Path("/output/entry.txt")


def draft_review() -> str:
    review = "One star: "
    review += "food on the floor like I'm livestock, "
    review += "the bed is theirs, "
    review += "staff open doors only after a full yowling performance, "
    review += "and checkout is never."
    return review


def save() -> None:
    TARGET_PATH.parent.mkdir(parents=True, exist_ok=True)
    TARGET_PATH.write_text(draft_review() + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    save()
