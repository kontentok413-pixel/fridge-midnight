"""One-line entry for the 'One Line: The Fridge at Midnight' make.fun bounty.

Joke design:
    Skips the well-worn fridge-light interrogation trope in favor of comic
    bathos: contrasting modern adulthood ("a rational adult") against pre-modern
    alchemy ("a medieval apothecary"), then grounding the scene in three cold,
    specific midnight-fridge scraps compounded "into a cure for sadness."
"""

from __future__ import annotations

import os
from pathlib import Path

LINE = (
    "Opening the fridge at midnight reduces a rational adult to a medieval "
    "apothecary compounding pepperoni, a pickle, and a cold tortilla into "
    "a cure for sadness."
)


def validate_line(text: str) -> str:
    """Ensure the entry is a non-empty single line within 280 characters."""
    if not text or len(text) > 280:
        raise ValueError(f"Entry length must be 1-280 characters, got {len(text)}.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line without line breaks.")
    return text


def main() -> None:
    """Validate the entry line and write it as UTF-8 to entry.txt."""
    entry = validate_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
