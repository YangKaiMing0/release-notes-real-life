"""Release Notes From Real Life.

Writes one brutally honest changelog line to /output/entry.txt.
Standard library only, deterministic output.
"""

import os

ENTRY = (
    'v2.3.1: Fixed "just one episode" playing six in a row. '
    "Root cause: autoplay, and me. Fix: none planned. (#4821)"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
