#!/usr/bin/env python3
"""Write the Bitcoin closing-price call for 7 December."""

import os
from pathlib import Path


ENTRY_TEXT = (
    "Bitcoin closes December seventh at $44,617 because capitulation "
    "liquidations and deeply negative funding fuel a short-covering "
    "squeeze, while spot bids defend the weekend low into the close."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
