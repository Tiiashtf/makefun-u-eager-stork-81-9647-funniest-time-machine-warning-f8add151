#!/usr/bin/env python3
"""Funniest Time Machine Warning Label.

Writes one line of text, at most 120 characters, to /output/entry.txt:
the funniest one-line warning label for a time machine.

The label turns a real hazard of time travel - meeting your duplicate
self - into the joke, keeps a straight face like a genuine safety
notice, and saves the surprise for the last few words.

Deterministic: no input, no network, no randomness. Every run writes
the same bytes.
"""

import os
import shutil

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

LABEL = (
    "WARNING: Never meet yourself. "
    "One of you will be disappointed, and it will be you."
)


def clear_contents(directory):
    """Remove only the contents of a directory, never the directory itself.

    Best-effort: an entry we cannot remove (for example a root-owned
    subdirectory inside a sticky parent) is left alone rather than
    failing the run.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path, ignore_errors=True)
            else:
                os.unlink(path)
        except OSError:
            pass


def main():
    if len(LABEL) > 120 or "\n" in LABEL or not LABEL.strip():
        raise SystemExit("label violates the 1-120 single-line rule")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)
    # Write to a temp file in the same directory, then rename, so a
    # partial write can never leave a truncated entry.txt behind.
    tmp_path = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")
    os.replace(tmp_path, OUTPUT_FILE)


if __name__ == "__main__":
    main()
