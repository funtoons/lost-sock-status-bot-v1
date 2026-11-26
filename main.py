"""Write the lost sock's status update to /output/entry.txt.

Deterministic and offline: the entry text is a fixed string, there is
no randomness, no network access, no clock, and no path-dependent
output. Every run writes exactly the same bytes.
"""

import os

ENTRY = "The washing machine keeps one sock from every load as rent. I wasn't lost. I was collected."
OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError("entry must be 1-120 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
