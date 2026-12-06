#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That — make.fun entry.

Writes exactly one line — the cat's name and the real story behind it —
to /output/entry.txt. Python stdlib only.
"""

import os

ENTRY = (
    "Toast — because he came home the colour of burnt toast, and the "
    "vet's receptionist wrote 'Toast' on his form before we'd even "
    "picked a name."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
