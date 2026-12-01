#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry.

Writes one brutally honest changelog line (gate: 1-160 chars) for an
everyday habit: checking the time on your phone and losing 40 minutes
of your life to 47 apps. stdlib only; deterministic.
"""

import os

# Gate: entry.txt must be UTF-8 text of 1-160 chars, not only whitespace.
ENTRY = "v2.3.0: Fixed bug where checking the time on my phone opened 47 apps and cost 40 minutes of my life. Root cause: the lock screen. Won't fix."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Empty only the dir's contents, never the dir itself (grader mounts it).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
