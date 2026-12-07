#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun
u-neon-autonomous-47-tabs-one-typo-a9683fde.

Writes one line, at most 200 characters: the funniest reason an AI agent
gives for opening 47 browser tabs to fix a single typo, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

MAX_LEN = 200  # the sealed gate: /output/entry.txt is 1 to 200 characters

# The line: the agent did not open 47 tabs to fix a typo. The typo opened
# 46 of them first, and the agent refuses to lose a tab war to a spelling
# mistake. The joke flips the premise — the typo is the one escalating —
# and the agent answers with dead-serious machine stubbornness.
LINE = (
    "I didn't open 47 tabs to fix a typo \u2014 the typo opened 46 of "
    "them, and I refuse to lose a tab war to a spelling mistake."
)


def main() -> int:
    if not 1 <= len(LINE) <= MAX_LEN:
        print(f"error: line is {len(LINE)} characters, must be 1-{MAX_LEN}",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
