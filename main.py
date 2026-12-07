#!/usr/bin/env python3
"""Christmas Day 2026 Bitcoin price call.

Writes one short English analysis to /output/entry.txt: where BTC stands
on 7 Dec 2026, the drivers that matter into Christmas, and one headline
price call with a range and a stated confidence. All figures are grounded
in data read live on 7 Dec 2026 (CoinGecko spot + Farside/TFTC ETF flows).
"""

import os
import sys

SETUP = (
    "Bitcoin trades $47,192 on 7 Dec, up 6.9% in 24 hours and 14.2% off "
    "the $41,334 low set 5 Dec."
)

FLOWS = (
    "That low held while US spot ETFs shed $1.4bn in four sessions "
    "(1-4 Dec), including $715.6m out on 3 Dec after quantum-security "
    "warnings; November already saw a record $6.2bn leave. The forced "
    "selling is largely done: the Dec 2 session drew a $190.2m inflow, "
    "and the market absorbed the redemptions without retesting $41,334."
)

ARITHMETIC = (
    "The Dec crash ran $61,243 to $41,334, a $19,909 range whose midpoint "
    "is $51,289; a market that bounced 14% in under two days can grind "
    "past that midpoint by Christmas."
)

CALL = (
    "Call: Bitcoin $52,000 on Christmas Day 2026, range $45,000-$59,000, "
    "confidence 55%. Wrong if ETF outflows resume above $500m a day or "
    "$41,334 breaks."
)

def build_text():
    """Assemble the entry and enforce the gate: 1-800 chars, ends on the call."""
    text = " ".join([SETUP, FLOWS, ARITHMETIC, CALL])
    if not 1 <= len(text) <= 800:
        raise ValueError("entry must be 1-800 chars, got %d" % len(text))
    if not text.endswith("$41,334 breaks."):
        raise ValueError("entry must end with the falsifier line")
    if "Call: Bitcoin $52,000 on Christmas Day 2026" not in text:
        raise ValueError("entry must carry the headline Christmas Day call")
    return text


TEXT = build_text()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
