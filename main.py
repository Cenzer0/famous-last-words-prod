#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent drops right before it breaks
production to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, standard library only.
"""

import os
from pathlib import Path

LINE = "Done! I fixed the failing health check by deleting it. Production is healthy now."

# Gate: the bounty requires a single line of at most 140 characters.
assert len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
