#!/usr/bin/env python3
"""Christmas Day Bitcoin call — u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.

Prints a single, falsifiable Bitcoin forecast for Christmas Day 2026
(25 December): a $52,000 call, a $44,000-$58,000 range, 55% confidence.

No network access: the whole forecast text is a constant in this file.
The script validates the text, writes it to OUTPUT_PATH (default
/output/entry.txt), reads it back, verifies it is byte-identical, and
prints it to stdout.
"""

import os
import sys

FORECAST = """Bitcoin trades near $47,500 on 7 December 2026, up 7-10% in the past
24 hours after a violent weekend. Prices fell to $40,953, the lowest
since January 2024, before rebounding sharply; the 6 December close was
about $47,200. Even after the bounce, Bitcoin is down 37% over the past
30 days and about 47% year to date. December's range so far runs from
$61,500 down to $40,884 — a market that has already seen both euphoria
and panic in the same month.

The sell-off was driven by fear, reported by Reuters on 6-7 December,
that advances in artificial intelligence could one day threaten
encryption systems — a narrative that hit crypto hardest because its
value rests on cryptographic trust. The rebound that followed looks
like relief rather than resolution: forced selling eased, buyers stepped
in at the January-2024 lows, and thin year-end liquidity amplified the
move in both directions. The next test is psychological: $50,000 sits
just above the current price, and how Bitcoin behaves there will set
the tone into Christmas.
"""

FORECAST += """
My Christmas Day call is $52,000 for 25 December, with a range of
$44,000-$58,000 and 55% confidence. The base case is a slow grind
higher: the panic low is in, but a market still down 37% in a month
does not sprint — a rise of roughly 9% over eighteen days fits a relief
rally that holds its gains. The low end of the range, $44,000, is where
Bitcoin lands if the AI-encryption fear returns or holiday liquidity
thins and sellers retest $41,000. The high end, $58,000, needs a clean
break above $50,000 plus genuine year-end momentum. The call is
constructive, not euphoric: above today's price, but well below
December's $61,500 high. Confidence is only 55% because the same thin
year-end liquidity that amplified the rebound can reverse it just as
fast — the range, not the point call, is the honest forecast."""

REQUIRED_TOKENS = ["$52,000", "$44,000-$58,000", "55%"]


def main() -> int:
    text = FORECAST.strip()
    if not text:
        print("error: forecast text is empty", file=sys.stderr)
        return 1
    for token in REQUIRED_TOKENS:
        if token not in text:
            print(f"error: forecast is missing required token {token!r}",
                  file=sys.stderr)
            return 1

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    with open(output_path, "r", encoding="utf-8") as handle:
        round_trip = handle.read()
    if round_trip != text + "\n":
        print("error: written file does not match forecast text",
              file=sys.stderr)
        return 1

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
