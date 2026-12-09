"""The Funniest Thing Your Phone Would Say - a make.fun entry.

Running this program writes the entry line to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

LINE = (
    "You have held me longer than any relationship, I know your 3 a.m. searches, "
    "your bank balance and every message you typed then deleted - "
    "and you still call me the distraction."
)


MAX_CHARS = 200  # the competition gate: entry.txt must be 1..200 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry line violates the gate: must be 1..200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
