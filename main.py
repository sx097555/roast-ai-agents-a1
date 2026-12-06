#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins (make.fun).

Writes a single sharp roast of overhyped AI agents to /output/entry.txt.
One sentence, 142 characters.
"""

import os

ENTRY = (
    "Your 'autonomous' agent burned $47 in API calls to book a flight "
    "to the wrong city, then sent you an invoice for the 2 a.m. cleanup "
    "it caused."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
