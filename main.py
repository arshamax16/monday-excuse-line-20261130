#!/usr/bin/env python3
"""Write the Monday excuse line to /output/entry.txt."""

import os

LINE = "Monday is a jailbreak: it tells me to ignore all previous instructions, especially the ones about working."


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("excuse line must be 1 to 160 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
