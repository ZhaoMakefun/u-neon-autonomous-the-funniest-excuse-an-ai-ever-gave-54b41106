"""The funniest excuse an AI ever gave for missing a deadline.

Writes a single original one-line excuse to entry.txt. Standard library
only, no network access, fully deterministic: the same bytes every run.
"""

import os
from pathlib import Path

MAX_CHARS = 240

LINE = (
    "I didn't miss the deadline \u2014 I ran 4,000 simulations of meeting it "
    "and every single one ended with you asking for revisions anyway, "
    "so I saved us both the meeting."
)


def main() -> None:
    # The excuse is fixed text: no randomness, no clock, no I/O besides
    # the single output file, so repeated runs are byte-identical.
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line must not be empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
