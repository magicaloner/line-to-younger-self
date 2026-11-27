"""Write the entry line to the output directory.

Competition: "One Line to Your Younger Self" on make.fun — write the
single line you would send your younger self if one line were all you
got. Judged blind. Entry must be 1 to 200 characters.

The line packs three pieces of advice into one breath: buy the
Bitcoin (money), skip the haircut (vanity), and stop trying to
impress people who won't remember your name in five years (other
people's opinions). Each piece is a regret a younger self would
recognise, and the three together land in one reading.

The harness runs `python3 main.py` and reads
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
"""

import os

LINE = "Buy the Bitcoin, skip the haircut, and stop trying to impress people who won't remember your name in five years."
# Three pieces of advice, in order: invest early, stop spending on
# appearances, and stop performing for an audience that forgets you.

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Self-check: the entry must be one non-blank line, 1-200 chars.
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
