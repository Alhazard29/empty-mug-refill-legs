#!/usr/bin/env python3
"""Write the empty mug's 3 PM refill text to /output/entry.txt.

The bounty gate accepts UTF-8 text of 1 to 159 characters, so the
program checks its own text against that limit before writing it.
"""

import os
from pathlib import Path

# One text message from the empty desk mug, in four short beats:
# the time, the owner's three hopeful checks, the mug's own check,
# and the closing flip.
SENTENCES = (
    "3:03 PM.",
    "You've checked me three times hoping coffee appeared.",
    "It hasn't.",
    "I checked too.",
    "We're both disappointed; only you have legs.",
)

TEXT = " ".join(SENTENCES)


def main() -> None:
    if not 1 <= len(TEXT) <= 159:
        raise ValueError("entry text must be 1 to 159 characters")
    os.umask(0o022)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
