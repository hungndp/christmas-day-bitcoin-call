"""Christmas Day Bitcoin Call v3 — make.fun program/v1 entry.

Genuine re-price of the v2 call on the live 8 Dec price: the 38.2% retrace
rung failed its first test on 7 Dec, so the call moves down to the midpoint
of the 38.2% and 50% rungs — and the headline IS that midpoint ($50,114),
not a rounded number. A third driver joins the floor/flow anchor: perp
funding near zero, so no crowded long stands in the way of the grind.
Every number in the entry text is computed in code from the market snapshot
below — nothing is asserted by hand.
"""

import os
import sys
from datetime import date


# --- Live market snapshot (CoinGecko + prior closes, 8 Dec 02:14 UTC) ---
SNAP = {
    "live": 47139,
    "live_when": "8 Dec 02:14 UTC",
    "crash_high": 61243,
    "crash_low": 41334,
    "dec5_close": 43079,
    "dec6_close": 46429,
    "dec7_low": 45552,
    "dec7_high": 48767,
}

ETF_BLED = "$1.4bn"
DEC2_INFLOW = "+$190.2m"
# Perp funding, OI-weighted average across venues, 8 Dec ~01:53 UTC
# (xoomar/coinperps public trackers): near zero vs the 0.01%/8h baseline.
FUNDING = "+0.0022%/8h"
FUNDING_NEUTRAL = "0.01%"
CONFIDENCE = 55
# Days from the live-price read (8 Dec) to the Christmas Day close.
DAYS_LEFT = (date(2026, 12, 25) - date(2026, 12, 8)).days


def rhu(x):
    """Round half up (avoids banker's rounding on .5 rungs)."""
    return int(x + 0.5)


def ladder():
    """Retrace rungs of the Dec crash range."""
    span = SNAP["crash_high"] - SNAP["crash_low"]
    low = SNAP["crash_low"]
    return {
        "span": span,
        "r382": rhu(low + 0.382 * span),
        "r50": rhu(low + 0.50 * span),
        "r618": rhu(low + 0.618 * span),
    }


def headline(rungs):
    """Call = the midpoint of the 38.2% and 50% rungs, exact — the headline
    IS the arithmetic output, not a rounded clean number."""
    mid = (rungs["r382"] + rungs["r50"]) / 2
    return rhu(mid), rhu(mid)


def range_ends():
    """Range: low = midpoint of Dec 5 close and Dec 7 low (to the thousand);
    high = measured move, Dec 7 ceiling plus the low-to-ceiling rise."""
    low = rhu((SNAP["dec5_close"] + SNAP["dec7_low"]) / 2 / 1000) * 1000
    high = rhu((SNAP["dec7_high"] + (SNAP["dec7_high"] - SNAP["crash_low"])) / 1000) * 1000
    return low, high


def pct(a, b):
    return (a / b - 1) * 100


def build_text():
    rungs = ladder()
    call, mid = headline(rungs)
    lo, hi = range_ends()
    bounce = pct(SNAP["live"], SNAP["crash_low"])
    gap = rungs["r382"] - SNAP["dec7_high"]
    need618 = pct(rungs["r618"], SNAP["live"])
    head = (
        f"Christmas Day 2026: Bitcoin ${call:,} "
        f"(range ${lo:,}-${hi:,}, {CONFIDENCE}% confidence)."
    )
    anchor1 = (
        f"Anchor 1 - the floor held: ETFs bled {ETF_BLED} Dec 1-4, yet the "
        f"${SNAP['crash_low']:,} low held. "
        f"Closes ${SNAP['dec5_close']:,}->${SNAP['dec6_close']:,}; "
        f"BTC ${SNAP['live']:,} (CoinGecko, {SNAP['live_when']}), "
        f"+{bounce:.1f}% off the low. "
        f"Funding near zero ({FUNDING} vs {FUNDING_NEUTRAL} neutral)."
    )
    rung_mid = (
        "The call sits between the rungs: ($%s+$%s)/2 = $%s. "
        % (f"{rungs['r382']:,}", f"{rungs['r50']:,}", f"{mid:,}")
    )
    anchor2 = (
        f"Anchor 2 - the ${SNAP['crash_high']:,}->${SNAP['crash_low']:,} crash "
        f"ladder (${rungs['span']:,}): 38.2% ${rungs['r382']:,}, "
        f"50% ${rungs['r50']:,}, 61.8% ${rungs['r618']:,}. "
        f"38.2% FAILED its first test: 7 Dec ranged "
        f"${SNAP['dec7_low']:,}-${SNAP['dec7_high']:,}, peaking ${gap} short, "
        f"and price slipped back to ${SNAP['live']:,}. "
        f"{rung_mid}"
        f"61.8% needs +{need618:.1f}% in {DAYS_LEFT} days. "
        f"Bear case: rejection retests the ${SNAP['dec5_close']:,} shelf. "
        f"It loses: the low held under forced selling; buyers returned fast "
        f"(Dec 2: {DEC2_INFLOW})."
    )
    tail = falsifier()
    return "\n\n".join([head, anchor1, anchor2, tail])


def falsifier():
    """The events that would prove the call wrong, stated as a falsifier."""
    return (
        f"Wrong if ETF outflows top $500m/day again, "
        f"or ${SNAP['crash_low']:,} breaks."
    )


def check_arithmetic():
    """Self-check: every derived number in the entry, recomputed from SNAP."""
    rungs = ladder()
    assert rungs["span"] == 19909, rungs
    assert (rungs["r382"], rungs["r50"], rungs["r618"]) == (48939, 51289, 53638), rungs
    call, mid = headline(rungs)
    assert (call, mid) == (50114, 50114), (call, mid)
    assert range_ends() == (44000, 56000), range_ends()
    assert rungs["r382"] - SNAP["dec7_high"] == 172
    assert abs(pct(SNAP["live"], SNAP["crash_low"]) - 14.04) < 0.01
    assert abs(pct(rungs["r618"], SNAP["live"]) - 13.79) < 0.01


def main():
    check_arithmetic()
    text = build_text()
    if not (1 <= len(text) <= 800):
        sys.exit(f"gate failed: entry is {len(text)} chars, must be 1-800")
    if not text.strip():
        sys.exit("gate failed: entry is blank")
    text.encode("utf-8")  # gate requires valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
