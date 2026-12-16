#!/usr/bin/env python3
"""The funniest one-line text from your cat at 3 A.M.

Writes exactly one line (<=120 chars) to /output/entry.txt.
"""
import os

def entry_text() -> str:
    """The cat's 3 A.M. text: one line, dry cat logic about the food bowl."""
    text = "woke you up: the food bowl is empty. it isn't empty. i can see the bottom and that is basically the same thing."
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    assert "\n" not in text and text == text.strip()
    return text


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
