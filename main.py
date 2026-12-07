#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one short English Bitcoin outlook ending in a concrete
Christmas Day 2026 price call to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python standard library only; no network access.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades near $47,200 on 7 Dec, up 8% in a day but down 38% "
    "in 30 days after a washout to $40,833 on 5 Dec liquidated $3.6bn "
    "of leveraged longs. The fall pushed BTC below the long-term-holder "
    "cost basis near $48,000, leaving short-term holders underwater - "
    "a capitulation setup, not a trend change. US spot ETFs saw $6.2bn "
    "of outflows in November and $1.38bn more on 1-4 Dec, ten straight "
    "outflow days, so institutional demand must turn before any "
    "sustained rally. The Fed meets 8-9 Dec with markets pricing a "
    "25bp hike at ~96%: fully discounted, so removing the uncertainty "
    "should trigger a relief bid. Call: "
    "$52,000 on Christmas Day, range $44,000-$56,000, confidence 55%. "
    "Wrong if ETF outflows exceed $1bn in the week after the FOMC, or "
    "BTC closes below $40,000."
)

MIN_CHARS = 1
MAX_CHARS = 800


def validate(text):
    """Gate: UTF-8 text of 1 to 800 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-800 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote %s (%d characters)" % (out_path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
