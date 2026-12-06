"""Emit the sharpest ETH price call for tomorrow as a plain text file.

The call itself lives in this module as a single constant, so the script
stays deterministic: same input, same output, every run.
"""

import os

# The call: direction first, evidence second, invalidation last.
# A single constant keeps every run byte-identical by construction.
CALL = (
    "ETH fades to $1,320 tomorrow. The bounce died at $1,421.85, today's "
    "high, just under the prior day's $1,427 — and hourly closes are "
    "already rolling over from $1,390. The +11.7% recovery ran on "
    "short-covering, not fresh spot demand, and every rally into $1,400 "
    "meets sellers exiting longs trapped since 5 Dec. Thin weekend books "
    "mean a dip under $1,360 finds no real bids until the $1,320 shelf "
    "where the grind began. Wrong on an hourly close above $1,422 — that "
    "clears today's high and proves buyers absorbed the rejection."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CALL)
    print("entry written to /output/entry.txt")


if __name__ == "__main__":
    main()
