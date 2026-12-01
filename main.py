"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes the tournament-winning one-line dating-app bio to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line was chosen from 30 candidates by an internal pairwise
tournament against the 8 one-liner winner rules (beat count >= 2,
final clause is the punch, >= 2 concrete specifics with digits,
dating-bio form fidelity, human stakes, 120-160 char budget,
A/B reframe, frame awareness) and the published judge brief:
a dating-app bio the vacuum itself would post, built from its own
life of crumbs, dust bunnies, battery docks and the sock it ate,
with the turn landing at the end.
"""

import os

LINE = (
    "Strong, silent type \u2014 until 2 a.m., I scream at your wall "
    "for 40 minutes. I eat crumbs, fear stairs, map your place on "
    "date one. Your sock is still inside me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
