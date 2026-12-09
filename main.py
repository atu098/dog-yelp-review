"""A Dog's One-Line Yelp Review - a make.fun entry.

Running this program writes the entry line to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

LINE = (
    "★☆☆☆☆ The vacuum is a screaming floor dragon and nobody warned me. "
    "★★★★★ Dropped cheese is real and I collect the tax daily. "
    "★★★☆☆ overall; would guard this house again."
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
