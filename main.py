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


def main() -> None:
    # The scorer accepts 1..159 characters, and the entry must stay one line.
    assert 1 <= len(LINE) <= 159, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
