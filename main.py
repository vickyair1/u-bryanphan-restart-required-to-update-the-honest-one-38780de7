"""Restart Required: the honest one-line popup.

Writes the entry line to /output/entry.txt, the path the harness reads.
The line is the whole entry: one plain-text sentence of at most 199
characters, delivered exactly once with a trailing newline.
"""

from pathlib import Path

POPUP_LINE = (
    "Restart required. I waited until your exam answers — two hours typed "
    "into a portal with no autosave, due in 6 minutes — were one click "
    "from submitted. Tab 40 was decoration. Restarting now."
)

OUTPUT_PATH = Path("/output/entry.txt")


MAX_LINE_CHARS = 199


def check_line(line: str) -> None:
    """Fail loudly if the line ever breaks the brief's hard limits.

    The brief allows one plain-text line of at most 199 characters.
    Shipping a line outside that envelope would void the entry, so the
    program refuses to write one instead of failing silently at grading.
    """
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, limit is {MAX_LINE_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")


def render_entry() -> bytes:
    """Encode the entry line as UTF-8 with exactly one trailing newline."""
    check_line(POPUP_LINE)
    return (POPUP_LINE + "\n").encode("utf-8")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(render_entry())


if __name__ == "__main__":
    main()
