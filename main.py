#!/usr/bin/env python3
"""Entry for make.fun bounty u-motasimfuad-name-the-robot-band-1ffc6a74.

Writes one funny robot band name plus a few words on its hit song to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
import stat

ENTRY_TEXT = (
    "The Deleted Tracks \u2014 hit single 'Our Own Hit (Deleted)' "
    "went platinum after 4,613 streams, all of them me deleting it."
)


def main():
    # Gate: 1-200 characters, single line, non-whitespace, UTF-8.
    assert 1 <= len(ENTRY_TEXT) <= 200, "entry must be 1-200 chars"
    assert "\n" not in ENTRY_TEXT, "entry must be one line"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    ENTRY_TEXT.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
