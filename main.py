#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes one short SOL price call for tomorrow (5 Dec 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, no network, deterministic.
"""

import os

CALL = (
    "SOL closes tomorrow (5 Dec, 13:40 UTC) at $68.50: BTC bounced off its "
    "$51,000 flush low and SOL held $62.35, so dip buyers should carry "
    "price toward the $68.05 half-retracement of the $73.75-$62.35 slide. "
    "Invalidated below $63.20, which breaks the flush-low defence and "
    "reopens $62.35."
)


def main():
    # Gate: entry.txt must be 1-300 chars of UTF-8 text, not only whitespace.
    text = CALL.strip()
    assert 1 <= len(text) <= 300, "call is %d chars, gate is 1-300" % len(text)
    assert text.count(". ") >= 1, "call must be one or two sentences"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
