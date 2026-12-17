#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes exactly one line (at most 140 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR, falling back to /output.
"""
import os
from pathlib import Path

LINE = (
    "\"Just wing the wedding speech, nerves make it charming\" — "
    "I toasted the bride's ex, then ate dinner in silence beside her father."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
