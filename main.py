#!/usr/bin/env python3
"""LateText entry: one App-Store-framed excuse line for being late to work."""
import os

ENTRY = (
    "LateText writes your boss an 8:07 excuse in one tap: "
    "'The 8:02 train took my laptop, badge, and dignity"
    "\u2014I'm boarding the next.' Download free."
)


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 160, len(text)
    assert len(text.encode("utf-8")) <= 500
    assert "\n" not in text and text.endswith("Download free.")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
