#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Entry for the make.fun bounty of the same name. The program writes one
line, at most 199 characters, to /output/entry.txt: the familiar
"your session has expired, please log in again" notice, rewritten to be
as funny and as painful as possible.

The line keeps the notice itself intact, then turns the sting up: the
unsaved work does not just vanish, it waves goodbye, walks out, and
changes the locks. The punchline lands on the final image, so the laugh
comes with a wince from anyone who has just lost work to a login screen.

Run locally:

    python3 main.py

Writes the line to /output/entry.txt (or ./output/entry.txt when
/output is not writable), and prints its character count.
"""
import os
import sys

# The entry: one line, 138 characters, no trailing blank line.
# The em dash before "please log in again" is the hinge: everything
# before it is the joke, everything after it is the notice itself.
LINE = (
    "Your session has expired. Everything you hadn't saved yet has just "
    "waved goodbye, walked out, and changed the locks — please log in again."
)

MAX_CHARS = 199


def check_line(line: str) -> None:
    """Refuse anything the gate would refuse: empty, multiline, too long."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(out_dir: str, line: str) -> str:
    """Write the line to entry.txt under out_dir; return the full path."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads the output as another user: keep it world-readable.
    os.chmod(out_path, 0o644)
    return out_path


def main() -> int:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        out_path = write_entry(out_dir, LINE)
    except OSError:
        # Local fallback: /output is not writable outside the sandbox.
        local_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        out_path = write_entry(local_dir, LINE)
    print(f"Wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
