#!/usr/bin/env python3
"""Write one laptop excuse to /output/entry.txt. Python 3.13 stdlib only."""

from pathlib import Path

# One breath, punch last: the icon's honesty is what spends the last percent.
EXCUSE = "I saved one percent for the battery icon and died of accuracy."


def main() -> None:
    text = EXCUSE.strip()
    if not text or text.isspace():
        raise SystemExit("entry is empty or whitespace")
    length = len(text)
    if not 1 <= length <= 200:
        raise SystemExit(f"length {length} not in 1..200")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    print(length)
    print(text)
    assert 1 <= len(text) <= 200


if __name__ == "__main__":
    main()
