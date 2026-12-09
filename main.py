#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins entry.

Writes exactly one sentence, at most 25 words, proving its writer is
human, as plain UTF-8 text to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR when set (local testing), otherwise /output, the
path the competition gate reads. Deterministic: the same line on every
run, no randomness, no network, no dependencies beyond the Python 3.13
standard library.
"""

import os
from pathlib import Path

LINE = (
    "At 2:47 in the morning, buying socks, I clicked 'I'm not a robot,' "
    "failed twice, then passed only by sneezing onto the screen mid-click."
)


def main() -> None:
    # Gate guard: UTF-8 text of 1 to 250 characters, not only whitespace.
    # Rubric guard: one sentence of at most 25 words.
    assert 1 <= len(LINE) <= 250
    assert "\n" not in LINE and LINE.strip() == LINE
    assert len(LINE.split()) <= 25
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
