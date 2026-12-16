#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

Writes the one line a fridge would text its owner at 3am to
entry.txt in the output directory.
"""

import os
from pathlib import Path

TEXT = (
    "it's 3am. you're not hungry, you're checking if the cheese "
    "changed its mind. it hasn't. close me gently and go to sleep."
)

MAX_CHARS = 160


def check(text: str) -> str:
    """Hold the text to the contest gate before writing anything."""
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text too long: {len(text)} > {MAX_CHARS} chars")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    return text


def main() -> None:
    # One text, sent at 3am, lowercase like a real late-night message.
    text = check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
