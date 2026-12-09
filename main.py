"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters, in the cat's own voice:
a review of its human's life choices. The program is deterministic:
the same line is written on every run.
"""

import os
from pathlib import Path

# The entry: a two-star review of the human's trades. Three things given
# up (a $70,000 salary, eight hours of sleep, and Priya), three things
# received in return (a laptop, a 2 a.m. deadline, and the cat), and
# the closing verdict that the cat is the only good decision on the list.
LINE = (
    "Two stars. You traded a $70,000 salary, eight hours of sleep and "
    "Priya for a laptop, a 2 a.m. deadline and me \u2014 and I am the only "
    "good decision you ever made."
)

MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} characters, cap is {MAX_CHARS}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
