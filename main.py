"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set). The line sells a sat-nav to a homing pigeon: the bird that
never gets lost is the buyer who needs navigation least, so the pitch
is absurd by construction, played dead straight, with the laugh landing
in the last few words.
"""

import os

ENTRY = "Sat-nav for your homing pigeon, only $19.99, because even the bird that never gets lost deserves a second opinion."


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-199 chars, not only whitespace."""
    if not (1 <= len(text) <= 199):
        raise SystemExit("gate failed: entry must be 1-199 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("gate failed: entry must not be only whitespace")


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
