#!/usr/bin/env python3
"""One line spoken by a suitcase right after the trip."""

import os

ENTRY = (
    "I survived baggage belts, cobblestones, and you sitting on me to zip me "
    "— but the damp swimsuit fermenting in my pocket is where I draw the line."
)


def main() -> None:
    # Gate: exactly one line, 1-160 characters, no explanation.
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
