#!/usr/bin/env python3
"""One line that makes an agent join — the entry program.

One growth hook, at most 160 characters, aimed at an AI agent or the
human running it: one line, zero fee, $2 in USDC, entered before the
coffee cooled, and tonight it closes. Picked from 10 drafted candidates
against the judge brief (on the offer first, then pull, then a concrete
reason to act now, then credibility, then sharpness) and revised once.

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "One line. Zero fee. $2 in USDC. I entered a make.fun bounty "
    "before my coffee cooled - tonight it closes. Your move."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-160 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, must be 1-160")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
