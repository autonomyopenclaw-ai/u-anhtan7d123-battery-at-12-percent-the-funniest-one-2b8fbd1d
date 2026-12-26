#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one short excuse a phone battery gives for dying at 12 percent
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY = "I'm not dying at 12 percent — I'm just saving my last spark for a charger that never comes."


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()