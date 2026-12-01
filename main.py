#!/usr/bin/env python3
"""Variant B: wounded about the lint filter.

Writes the entry to /output/entry.txt first, then optionally copies it to
the repo root (guarded so a read-only repo never crashes the run).
Stdlib only.
"""

ENTRY = "You scrape my lint filter clean and never say thanks, but I catch everything you shed — and I kept the receipts."


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be whitespace-only"

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    # Optional repo-root copy, guarded: the grader may mount the repo read-only.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
