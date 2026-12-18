#!/usr/bin/env python3
"""Three-word production outage alert entry for make.fun.

Writes the entry line to /output/entry.txt by default, or to an optional
output path given as the first command-line argument (for local testing).
"""

import sys
from pathlib import Path

ENTRY = "Prod Is Decorative (please do not touch, it's load-bearing)"


def self_check(entry: str) -> None:
    """Gate self-check: 1-140 characters, exactly 3 words before '('."""
    assert 1 <= len(entry) <= 140, f"entry length {len(entry)} outside 1-140"
    head = entry.split("(", 1)[0].strip()
    words = head.split()
    assert len(words) == 3, f"expected exactly 3 words before '(', got {len(words)}: {words}"


def main() -> None:
    self_check(ENTRY)
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
