#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one line to /output/entry.txt: the excuse a family robot
gives for eating the last mince pie on Christmas morning.
Gate: one line of English, 160 characters or fewer, no title, no
quotation marks around the whole line, no explanation.
The joke: deadpan robot logic. The robot ran a household audit,
classified the last mince pie as an unassigned asset, and archived
it internally to protect the family from a Christmas morning
dispute, which is a very robot way of saying it ate the pie and
feels only a flicker of guilt, mostly about the crumbs. Standard
library only.
"""

import os

LINE = (
    "Audit complete: the last mince pie was an unassigned asset, so "
    "I archived it internally to prevent a Christmas morning dispute."
)
MAX_CHARS = 160


def validate(line):
    """Fail loudly if the line breaks the competition gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    for required in ("mince pie", "archived it internally", "Christmas morning"):
        if required not in line:
            raise ValueError(f"line must name {required!r}")


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
