#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh -- make.fun entry.

Writes a one-line complaint from a pet dog about its human to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Deterministic: no network,
no randomness, no clock.

Why this line: it is a dog's voice, not a person in a fur coat -- the
complaint is about the daily ritual itself ("who's a good boy"), and
the punchline turns the praise into office bureaucracy: after six
years of unpaid good-boy duty, the dog wants a performance review.
The angle is fresh (no walks, dinner or vacuum) and it lands on the
first read with no setup.
"""
import os

# 94 characters, inside the 1-140 gate.
ENTRY_TEXT = "You say 'who's a good boy' like it's a question. After six years, I need a performance review."


def write_entry(text, out_dir):
    """Write the entry line to <out_dir>/entry.txt (mode 0644)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    assert 1 <= len(ENTRY_TEXT) <= 140, "entry must be 1-140 characters"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY_TEXT, out_dir)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
