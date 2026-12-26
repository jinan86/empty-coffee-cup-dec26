#!/usr/bin/env python3
"""Write one text message from an empty coffee mug at 3 PM to /output/entry.txt.

The mug has been empty since noon and has stopped being polite about it.
Standard library only, offline, deterministic.
"""

import os
import sys

ENTRY = (
    "No rush. It's only 3 PM, I've only been empty since noon, and the "
    "water cooler just asked if I'm single now. Refill whenever. I'm fine. "
    "Totally fine."
)

MAX_CHARS = 160


def validate(text):
    """Return the text if it passes the gate, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text.count(".") < 2:
        raise ValueError("entry needs its deadpan full stops to land")
    encoded = text.encode("utf-8")  # must be encodable as UTF-8
    if len(encoded) > MAX_CHARS + 16:
        raise ValueError("entry is too heavy in UTF-8 bytes for a text message")
    return text


def output_path():
    """Prefer /output/entry.txt; fall back to a local output/ directory."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main():
    text = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Re-read and re-validate exactly what landed on disk.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text + "\n":
        raise ValueError("written entry does not match the validated text")
    validate(written.rstrip("\n"))
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
