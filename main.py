#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the final line a phone battery says to its owner at 1%,
just before the screen goes black, to <output dir>/entry.txt.

Standard library only. Deterministic: the same line every run.
"""

import os

# The battery's last words. Chosen for the sting in the tail:
# petty, specific about what the owner did with its final charge,
# and painfully true to anyone who has ever argued online.
ENTRY = "You burned my last 20% arguing with a stranger in the comments. He never even replied."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
