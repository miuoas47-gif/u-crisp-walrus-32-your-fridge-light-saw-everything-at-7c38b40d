#!/usr/bin/env python3
"""Write the fridge light's 3 a.m. testimony to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I lit you leveling your sister's cold meatloaf at 3 a.m., "
    "mumbling 'looks untouched now'; at breakfast you'll blame "
    "the dog again, a suspect short on thumbs."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
