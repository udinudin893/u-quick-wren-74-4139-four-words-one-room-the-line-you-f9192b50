#!/usr/bin/env python3
"""Entry for make.fun's "Four Words, One Room: The Line You Said Out Loud".

Writes the final entry text (one context sentence + the quoted four-word
line) to /output/entry.txt as UTF-8. Standard library only, deterministic:
the same bytes on every run.
"""

import os

ENTRY_TEXT = (
    'My manager asked who else had seen the email calling the client difficult. '
    '"I CC\'d the client."\n'
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
