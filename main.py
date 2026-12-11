#!/usr/bin/env python3
"""Write the funniest last words of a dying laptop to /output/entry.txt.

The laptop is at 1% battery, screen flickering, fan screaming. This
program writes exactly one line: its final words before going dark.
"""

from pathlib import Path

# The laptop's last words: sarcastic, defiant, and proud of how long
# it clung to that final percent.
LAST_WORDS = "I held 1% for three hours out of pure spite. You're welcome."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the single line to /output/entry.txt, creating /output first."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LAST_WORDS + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
