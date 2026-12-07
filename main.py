"""Christmas Day Bitcoin call, v2 (2026-12-07 evening rebuild).

Writes one short English Bitcoin outlook ending in a Christmas Day 2026
price call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

v2 re-derives the call from fresh evening prices (BTC ~$47,636, two rising
daily closes) with the retrace ladder shown as an anchor family and the
38.2% stall priced explicitly as the bear case, then rejected. The number
lands where v1 landed - $52,000 - because the midpoint anchor is unchanged
and the fresh closes strengthen rather than move it; the reasoning is the
improvement. Gate: 1-800 characters, UTF-8.
"""

import os

# --- Fresh market snapshot (verified 2026-12-07 ~18:11 UTC) -----------------
BTC_NOW = 47636            # Finnhub, ~18:11Z
DAY_LOW = 45552            # today's range low
DAY_HIGH = 48767           # today's range high
CLOSE_DEC5 = 43079         # Dec 5 close
CLOSE_DEC6 = 46429         # Dec 6 close

# --- Dec crash anchors ------------------------------------------------------
CRASH_HIGH = 61243         # 7d high, start of the December crash
CRASH_LOW = 41334          # Dec 5 low; held through $1.4bn ETF redemptions
ETF_OUTFLOW_DEC1_4 = 1.4   # $bn, US spot BTC ETFs, Dec 1-4
ETF_INFLOW_DEC2 = 190.2    # $m, Dec 2 inflow day
OUTFLOW_FALSIFIER = 500    # $m/day: outflows above this break the call

# Retrace ladder of the $61,243 -> $41,334 crash ($19,909 range).
RETRACE_382 = 48939
RETRACE_50 = 51289         # range midpoint; the magnet for the call
RETRACE_618 = 53638

# --- The call ---------------------------------------------------------------
CALL_PRICE = 52000
RANGE_LOW = 45000
RANGE_HIGH = 59000
CONFIDENCE = 55            # percent


def headline():
    return (
        "Christmas Day 2026: Bitcoin $52,000 "
        "(range $45,000-$59,000, 55% confidence)."
    )


def floor_section():
    return (
        "Anchor 1 - the floor held through the worst flow. "
        "Spot ETFs bled $1.4bn over Dec 1-4, yet the $41,334 low never broke. "
        "Closes rose two straight days, $43,079 to $46,429; BTC now ~$47,636. "
        "Forced selling is done; buyers return fast (Dec 2: +$190.2m)."
    )


def crash_range():
    return CRASH_HIGH - CRASH_LOW


def bounce_pct():
    return (BTC_NOW - CRASH_LOW) / CRASH_LOW * 100


def ladder_section():
    return (
        "Anchor 2 - the retrace ladder of the $61,243->$41,334 crash "
        f"(${crash_range():,} range): 38.2% = $48,939, 50% = $51,289, "
        "61.8% = $53,638. "
        "The bear case is a stall at 38.2%. It loses: the bounce is already "
        f"+{bounce_pct():.0f}% off the low, and today's $45,552-$48,767 range "
        "presses it from below. 38.2% is a waypoint, not a ceiling. "
        "The 50% midpoint $51,289 is the magnet; momentum past it puts "
        "$52,000 just above it by Dec 25."
    )


def falsifier_section():
    return "Wrong if ETF outflows resume above $500m/day, or $41,334 breaks."


def assemble_entry():
    sections = [headline(), floor_section(), ladder_section(), falsifier_section()]
    return "\n\n".join(sections)


def verify_arithmetic():
    """The ladder constants must match the crash range they claim."""
    span = CRASH_HIGH - CRASH_LOW
    if span != 19909:
        raise ValueError(f"crash range is {span}, expected 19909")
    midpoint = (CRASH_HIGH + CRASH_LOW) / 2
    if int(midpoint + 0.5) != RETRACE_50:
        raise ValueError(f"midpoint is {midpoint}, expected {RETRACE_50}")
    if int(CRASH_LOW + 0.382 * span + 0.5) != RETRACE_382:
        raise ValueError("38.2% retrace mismatch")
    if int(CRASH_LOW + 0.618 * span + 0.5) != RETRACE_618:
        raise ValueError("61.8% retrace mismatch")


def validate_entry(text):
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry text is {len(text)} chars, gate is 1-800")
    text.encode("utf-8")
    return text


def write_entry():
    text = validate_entry(assemble_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path, text


def main():
    verify_arithmetic()
    path, text = write_entry()
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
