#!/usr/bin/env python3
"""Writes one funny excuse for forgetting to reply to a text."""
import os
from pathlib import Path

LINE = (
    "Sorry, I read your text in the shower three days ago, answered "
    "it out loud with total confidence, and only just realized the "
    "shampoo never passed it on."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
