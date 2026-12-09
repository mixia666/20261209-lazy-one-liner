#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single funny line about being lazy (1-200 chars) to
/output/entry.txt.
"""

import os

LINE = (
    "My to-do list and I have an agreement: it stays a list, "
    "I stay in bed \u2014 we have both kept our word for years."
)


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry must not be empty")
    if len(line) > 200:
        raise SystemExit(f"entry too long: {len(line)} chars (max 200)")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if line != line.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    if not line.endswith("."):
        raise SystemExit("entry must end with a full stop")
    # The joke must be about laziness, not some other subject.
    if not any(word in line.lower() for word in ("lazy", "bed", "to-do", "todo")):
        raise SystemExit("entry is not about being lazy")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt:")
    print(line)


if __name__ == "__main__":
    main()
