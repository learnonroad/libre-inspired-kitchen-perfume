"""Write the inspired-by Libre kitchen perfume recipe to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Inspired-by Libre, 30 g batch. Weigh: lavender oil 1.0 g, orange "
    "blossom absolute 0.7 g, jasmine absolute 0.4 g, mandarin oil 0.5 g, "
    "blackcurrant bud absolute 0.1 g, vanilla absolute 0.6 g, cedarwood oil "
    "0.3 g, amber accord 0.4 g, perfumer's alcohol 26.0 g. Steps: add oils "
    "and absolutes to a clean glass bottle, swirl; add half the alcohol, "
    "shake 30 seconds, rest 24 hours; add the rest and macerate 14 days in a "
    "cool dark place, shaking every 2 days, then cure 7 days. Filter if "
    "cloudy. Safety: patch-test one drop inside the elbow for 24 hours; "
    "avoid eyes, flames and broken skin. Lavender should open clean, orange "
    "blossom warm the middle, vanilla-amber stay last."
)


def write_entry(text: str) -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def entry_text() -> str:
    return ENTRY_TEXT


def main() -> None:
    write_entry(entry_text())


if __name__ == "__main__":
    main()
