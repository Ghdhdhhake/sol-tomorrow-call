#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

The contest asks for a one or two sentence Solana price call for
tomorrow (6 December 2026): a concrete price, the market thesis
behind it, and an invalidation level. Solana traded near $57 on
5 December 2026 after a flush to $52 on 4 December, down about 18%
in a day; this entry calls a dead-cat bounce. The entry is at most
300 characters; the assert below enforces that before any file is
written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 230 characters — SOL $64 by 6 December, invalid below $52.
ENTRY = "SOL closes Dec 6 at $64: the $52 flush was capitulation on record volume, dip buyers are already defending $55, and a dead-cat bounce toward the $65 shelf is the path of least resistance. Wrong if SOL loses $52 \u2014 then $45 is next."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 300
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
