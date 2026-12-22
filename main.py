# Empty Mug, 3 PM — make.fun entry.
#
# The joke is jealousy, not thirst alone. Plenty of mugs can
# say they are empty; this one has been keeping score since
# 11, reduced to a brown ring and spite, while the water
# bottle beside it got refilled twice in full view. So the
# text reads like a small witness statement: the refill ask
# comes last, backed by the quiet threat of "i saw
# everything" — the mug has had all afternoon to watch.
#
# Channel: the grader runs this file with stdin closed and
# reads /output/entry.txt afterwards, so nothing here reads
# stdin or prints the entry. The line goes to
# $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
# /output/entry.txt. The output directory itself is never
# chmodded, removed, or renamed — the grader runs as
# uid 65534 against a root-owned /output mount, and touching
# the directory would fail the run. No network, no randomness:
# the bytes are the same on every execution.

import os
import sys

# The entry line, assembled from its beats so each can be
# weighed on its own: who is texting, how long it has been
# empty and what is left of it, the rival's two refills, and
# the closing ask with its witness threat. Joining the parts
# with single spaces reproduces the line exactly. The bounty
# gate allows 1 to 160 UTF-8 characters of text that is not
# only whitespace; the joined line measures 135 characters
# (135 bytes, pure ASCII), leaving 25 unused. Lowercase
# throughout because it is a text message, not a memo, and
# "twice" is spelled out because the mug counted. The 11
# matters too: four hours empty is a grievance with a
# timestamp, not a mood, and it puts the last coffee safely
# in the morning the owner has already forgotten.
LINE_PARTS = (
    "hey, it's your mug. 3pm, empty since 11,",
    "just a brown ring and spite.",
    "the water bottle got refilled twice.",
    "refill me, i saw everything.",
)
LINE = " ".join(LINE_PARTS)

MAX_CHARS = 160


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Control characters would survive the character-count gate
    # but garble the judge's copy; reject them so the file the
    # grader reads is exactly the printable line checked here.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")


def main() -> int:
    check_line(LINE)

    # An empty or whitespace-only $MAKEFUN_OUTPUT_DIR is treated
    # as unset: it is a mis-set environment, not a request to
    # write nowhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the file must be exactly the one
    # line, so what the grader reads is what check_line
    # approved, byte for byte.
    data = LINE.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    # Read the file back and compare it byte for byte with
    # what was meant to land there. If the write came up short
    # or garbled, failing loudly here beats handing the judge
    # a truncated text with the punchline cut off.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt does not match the line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
