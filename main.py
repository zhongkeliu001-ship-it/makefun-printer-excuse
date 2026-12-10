#!/usr/bin/env python3
"""The Printer Excuse Open - acct1 entry.

Writes a single original excuse line to /output/entry.txt.
Deterministic, standard library only.
"""

import os
from pathlib import Path

EXCUSE = (
    "The printer waited until my deadline was five minutes away, "
    "then retired on the spot to become a very expensive paperweight."
)


def main() -> None:
    out_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
