#!/usr/bin/env python3
"""Entry for make.fun: Your Dog's One-Line Yelp Review of Living With You.

Writes one line (at most 199 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os
import sys

# Draft notes
# - Yelp voice: stars first, then complaint, then the reason to stay.
# - Four stars says the dog is basically happy, which is funnier.
# - "Great human, terrible restaurant" splits person from service.
# - Brown pebbles is exactly how kibble looks from floor level.
# - The chef eating steak standing up is the one exact detail.
# - Standing up matters: he does not even sit to enjoy it.
# - The good side of the bed is the thing it keeps coming back for.
# - "Renew my lease daily" turns the review into a tenant joke.
# - Rejected: slipper jokes, the brief itself names that detail.
# - Rejected: walk-schedule complaints, too stock for this judge.
# - Kept one household, one dog, one human, no extra cast.
# - Stars use unicode so the rating reads at a glance.
# - Length checked against the 199-character gate below.
# - Final pass: complaint and affection in a single breath.
# - Revision: lease joke kept; a "would return" ending was flatter.

LINE = (
    "★★★★☆ Great human, terrible restaurant: dinner is the same brown "
    "pebbles, the chef eats steak standing up, but he lets me sleep on "
    "the good side of the bed, so I renew my lease daily."
)

CAP = 199


def main() -> int:
    if not (1 <= len(LINE) <= CAP) or not LINE.strip():
        print(f"gate check failed: {len(LINE)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
