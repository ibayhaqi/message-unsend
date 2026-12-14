#!/usr/bin/env python3
"""Write the unsendable message to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Final candidate (81 chars; 82 with the trailing newline the gate
# counts, well under the 160 cap), verified by code 2026-12-14.
# A confession to the right person, not a wrong-chat accident: the
# judge brief ranks "wish I had never sent it" above "sent to the
# wrong person". The twist is not the affair but that mom already
# knows, named ("Lisa") so it reads typed, not copywritten, and the
# child was asked to act surprised -- so dad's planned confession is
# already stale. No explanation of the regret; the line is the regret.
# See docs/kandidat.md for the beat-by-beat critique and backups.
ENTRY = (
    "dad, mom knows about Lisa. she asked me to act surprised "
    "when you finally tell us"
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
