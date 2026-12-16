#!/usr/bin/env python3
"""The funniest one-line text from your cat at 3 A.M.

Writes exactly one line (<=120 chars) to /output/entry.txt.
"""
import os

TEXT = "woke you up: the food bowl is empty. it isn't empty. i can see the bottom and that is basically the same thing."

def main() -> None:
    assert 1 <= len(TEXT) <= 120, f"entry must be 1-120 chars, got {len(TEXT)}"
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
