#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe — text entry.

Writes one line (at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and verifies it.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Toast a soft bun; sear a thin salted beef patty, melt American cheese "
    "on top, add 2 pickles, diced onion, ketchup and mustard, wrap 1 min "
    "so it steams soft."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(LINE + "\n", encoding="utf-8")

    raw = dest.read_bytes()
    text = raw.decode("utf-8")  # gate requires valid UTF-8
    assert text.strip() == LINE
    assert len(text.strip().splitlines()) == 1, "must be a single line"
    assert "\n" not in LINE and 1 <= len(text) <= 160, f"length {len(text)}"
    for word in ("bun", "beef patty", "cheese", "pickles", "onion",
                 "ketchup", "mustard"):
        assert word in LINE, f"missing {word}"
    print(f"OK entry.txt {len(LINE)} chars (+newline = {len(text)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
