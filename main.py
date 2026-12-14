#!/usr/bin/env python3
"""Write the fridge light's 3 a.m. testimony to entry.txt."""

import os
import sys
from pathlib import Path

# Revised: the excuse now matches the act itself (leveling the meatloaf
# while mumbling about making it even), and the blame turn is cut to a
# deadpan punch -- "still" implies the dog has been framed before.
LINE = (
    "I lit you leveling your sister's cold meatloaf at 3 a.m., "
    "mumbling 'just making it even'; at breakfast you'll blame "
    "the dog, still no thumbs."
)


def main() -> int:
    assert LINE.strip() and "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, limit 160"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
