#!/usr/bin/env python3
"""Write one excuse line to /output/entry.txt.

The bounty asks for the funniest reason an AI agent gives for adding a
400-line config file just to print hello world. My answer is a fixed,
hand-written line, so every run produces exactly the same bytes and the
judge always reads the joke I meant to tell, never a variation of it.
"""

import os
import sys

# The excuse, tightened after a local run of the first draft: it now
# names the agent outright, drops the softening words, and keeps the
# punchline — a performance review for a greeting — as the last beat.
EXCUSE = (
    "One print('hello world') looked unemployed, so as a responsible "
    "AI agent I hired 400 lines of config to manage it, monitor it, "
    "and schedule its performance review."
)

MAX_CHARS = 300


def output_path(argv):
    """Choose where the entry is written.

    The grader runs this program with no arguments and reads
    /output/entry.txt. A command-line path, or the MAKEFUN_OUTPUT_DIR
    environment variable, only exists so I can try the program locally
    without touching the grader's directory.
    """
    if len(argv) > 1:
        return argv[1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_line(line):
    """Refuse to write anything that would fail the gate.

    The gate wants UTF-8 text of 1 to 300 characters, not only white
    space. The brief wants a single line, so I also reject embedded
    newlines and stray padding before anything reaches disk.
    """
    assert 1 <= len(line) <= MAX_CHARS, "excuse outside 1-300 char gate"
    assert line.strip(), "excuse must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    assert line == line.strip(), "excuse has leading/trailing whitespace"
    lowered = line.lower()
    assert "config" in lowered, "the joke must mention the config file"
    assert "hello world" in lowered, "the joke must mention hello world"
    assert "400" in line, "the joke must keep the 400-line absurdity"


def main(argv):
    check_line(EXCUSE)
    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (EXCUSE + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), (
        "file must end with exactly one newline"
    )
    with open(path, "wb") as handle:
        handle.write(data)

    # Read the file back and prove the bytes on disk are the joke,
    # whole and unchanged, with exactly one line in the file.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    assert written.decode("utf-8").rstrip("\n") == EXCUSE
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
