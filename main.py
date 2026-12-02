"""Entry for make.fun's Funniest One-Line Programmer Horoscope.

Writes one line (at most 159 characters) to /output/entry.txt: a
horoscope for a programmer. Standard library only; deterministic.
"""

import os

LINE = (
    "Mercury retrogrades into your deploy pipeline: today you will "
    "fix a bug by deleting the feature, and your PM will call it "
    "a roadmap decision."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(text: str) -> None:
    """Enforce the entry contract: one single line of 1..159 characters,
    not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry must be non-empty")
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry is {len(text)} chars, must be 1-159")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    # The scorer accepts 1..159 characters, and the entry must stay one line.
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
