"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required. I waited until your exam answers — two hours typed "
    "into a portal with no autosave, due in 6 minutes — were one click "
    "from submitted. Tab 40 was decoration. Restarting now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
