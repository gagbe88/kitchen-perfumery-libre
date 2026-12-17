#!/usr/bin/env python3
"""Write the entry recipe for the make.fun kitchen perfumery contest."""

import re
from pathlib import Path

RECIPE = (
    "Kitchen Libre: my own blend from the public notes of Libre, not its proprietary formula. "
    "One 30 ml bottle. Top notes: lavender 0.9 g, mandarin 0.6 g, blackcurrant 0.3 g, petitgrain 0.3 g. "
    "Heart notes: lavender 0.75 g, orange blossom 0.6 g, jasmine 0.3 g. "
    "Base notes: musk 0.6 g, vanilla 0.3 g, cedar 0.15 g, ambergris accord 0.15 g. "
    "Weigh the base oils in a glass jar with a 0.1 g scale and stir. Add the heart oils, stir, then the top oils last "
    "to keep them bright. Pour in 22 g of perfumer's alcohol, close the jar and swirl gently. "
    "Macerate in a dark cupboard for three weeks, shaking every few days. "
    "Chill for a day, filter through a coffee filter into your bottle and label it. "
    "Patch test on your inner wrist and wait 24 hours before wearing. Never use on broken skin."
)
MIN_CHARS = 650
MAX_CHARS = 780
OUTPUT_DIRS = (Path("/output"), Path("output"))
GRAM = re.compile(r"(\d+(?:\.\d+)?) g")
TOOL_GRAMS = ("0.1 g scale",)


def gram_total(text: str) -> float:
    cleaned = text
    for phrase in TOOL_GRAMS:
        cleaned = cleaned.replace(phrase, "")
    return round(sum(float(amount) for amount in GRAM.findall(cleaned)), 2)


def write_entry(text: str) -> Path:
    failure = None
    for folder in OUTPUT_DIRS:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text, encoding="utf-8")
            return target
        except OSError as exc:
            failure = exc
    raise SystemExit(f"could not write entry.txt: {failure}")


def main() -> None:
    count = len(RECIPE)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise SystemExit(f"recipe is {count} characters, outside {MIN_CHARS} to {MAX_CHARS}")
    target = write_entry(RECIPE)
    print(f"recipe: {RECIPE}")
    print(f"characters: {count}")
    print(f"gram total: {gram_total(RECIPE)} g")
    print(f"written to: {target}")


if __name__ == "__main__":
    main()
