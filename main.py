#!/usr/bin/env python3
"""One-line excuse: why my 400-line config file prints hello world.

Writes exactly one line to /output/entry.txt (OUTPUT_DIR overrides the
directory for local testing). Nothing else is written anywhere.
"""
import os

ENTRY = (
    "I wrote a 400-line config file so `hello_world: true` could survive "
    "an audit: 120 lines of locales, 80 of retries, 199 explaining why "
    "deleting any of it breaks production's only sentence, and line 400 "
    "pages Marcus at 3:14 a.m."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 300 characters, not only white space, one line.
    assert 1 <= len(ENTRY) <= 300, f"entry is {len(ENTRY)} chars, gate is 1-300"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
