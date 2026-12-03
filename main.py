#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun bounty entry.

Writes a single patch-note line for Planet Earth v2.0 to /output/entry.txt.

The line is a dry changelog entry: a nerf that shipped, immediately
undercut by a known issue the planet still carries. It recasts a true,
mildly annoying fact of life — mosquitoes always find you in the dark —
as a software change, keeping a straight engineer's face.

Deterministic: the same line on every run. No input, no network,
no randomness, no environment secrets.
"""

import os

# The patch note. 88 characters, inside the 1-180 gate.
# Why this line: it commits to the changelog fiction twice over — a nerf
# that shipped, then a known issue that quietly cancels it. The joke is
# the contradiction, not an explanation of it.
ENTRY = "Nerfed mosquitoes: they can no longer find you in the dark. Known issue: they still can."


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry is {len(line)} chars, outside the 1-180 gate")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the line, no trailing newline, so the file is the entry.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
