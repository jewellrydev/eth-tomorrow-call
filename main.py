"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a one-sentence ETH call for the next trading day to /output/entry.txt.

Derivation (all numbers from CoinGecko daily closes, fetched 2026-12-09):
  - Weekly crash: $1,645.41 high -> $1,328.51 low = $316.90 range.
  - Bounce: $1,328.51 -> $1,443.47 = $114.96, only 36.3% of the crash
    (114.96 / 316.90), stalling under the 38.2% crash-retrace ceiling
    ($1,328.51 + 0.382 x $316.90 = $1,449.57).
  - Direction DOWN: short-covering is spent at that ceiling, so sellers
    retest the $1,328.51 low.
  - Invalidation: a daily close above $1,449.57 breaks the ceiling and
    kills the thesis.
"""

import os

ENTRY = (
    "ETH falls tomorrow: the bounce from $1,328.51 to $1,443.47 reclaimed "
    "only 36.3% of the $316.90 crash and stalled under the 38.2% ceiling "
    "at $1,449.57, so spent shorts yield a retest of the low; "
    "invalid on a daily close above $1,449.57."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
