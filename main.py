#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (round 2, Dec 9, 2026).

A deterministic, stdlib-only price call for BTC's Dec 9, 2026 daily close,
computed in-session from fresh Dec 8, 2026 market research.

Fresh facts (Dec 8, 2026, ~10:35 UTC, Binance/CoinGecko aggregates):
  * BTC now            $47,531 (24h range $46,066-$48,267)
  * Dec 5 flush low    $40,833 (close $43,079) - quantum-scare capitulation
  * Dec 6 close        $46,429 (high $47,314)
  * Dec 7              open $46,428, high $48,767, low $45,868, close $47,428
  * Dec 8 so far       open ~$47,428, high $48,267, low $46,550
  * Fed decision Dec 9, 14:00 EST: 25bp HIKE to 4.00-4.25% expected,
    ~97% priced (Polymarket: 97.15% hike, 0.3% cut) - the hike is a non-event
  * Fear & Greed 6-7 (extreme fear); ETF inflows returning; BlackRock /
    Coinbase / Fidelity backing a quantum-resistant signature plan.

Model: Fibonacci structure of the $40,833 -> $48,767 bounce swing, plus a
scenario-weighted expected value for the Fed-day close. The bounce is
cooling (+7.8% Dec 6, +2.2% Dec 7, ~flat Dec 8) and the Dec 7 high was
rejected, so the call is a grind back toward that high, not through it.
"""

import os

# --- Fresh market data (Dec 8, 2026, ~10:35 UTC) ---------------------------
NOW = 47_531            # BTC spot, USD
LOW_DEC5 = 40_833       # Dec 5 flush low (quantum-scare capitulation)
HIGH_DEC7 = 48_767      # Dec 7 high - rejected, the resistance to retest
LOW_DEC7 = 45_868       # Dec 7 low
CLOSE_DEC7 = 47_428     # Dec 7 close
LOW_DEC8 = 46_550       # Dec 8 intraday low so far
HIGH_DEC8 = 48_267      # Dec 8 intraday high so far

# --- Fibonacci structure of the bounce swing --------------------------------
SWING = HIGH_DEC7 - LOW_DEC5                    # 7,934
FIB_236 = HIGH_DEC7 - 0.236 * SWING            # 46,894.6 - first support
FIB_382 = HIGH_DEC7 - 0.382 * SWING            # 45,736.2 - deeper support
assert FIB_236 < NOW < HIGH_DEC7, "bounce structure intact: above 0.236 Fib"

# --- Momentum is cooling: the bounce is losing steam, not accelerating -------
GAIN_DEC6 = (46_429 - 43_079) / 43_079       # +7.8% close-to-close Dec 6
GAIN_DEC7 = (47_428 - 46_429) / 46_429       # +2.2% close-to-close Dec 7
GAIN_DEC8 = (NOW - CLOSE_DEC7) / CLOSE_DEC7  # ~+0.2% so far Dec 8
assert GAIN_DEC6 > GAIN_DEC7 > GAIN_DEC8 >= 0, "gains decaying: grind, not run"

# --- Scenario-weighted Fed-day close (Dec 9) --------------------------------
# The 25bp hike is 97% priced, so the hike itself moves nothing; the close
# depends on the dots and the presser tone at 14:00/14:30 EST. Decaying
# gains cap the base case below the rejected Dec 7 high.
SCENARIOS = [
    # (weight, close, label)
    (0.55, 48_150, "base: hike as priced, event risk passes, drift to high"),
    (0.25, 46_200, "hawkish dots: Fib 0.236 breaks, tests Dec 8 low"),
    (0.20, 49_800, "dovish relief: through the high, ETF inflows + covering"),
]
assert SCENARIOS[0][1] < HIGH_DEC7, "cooling gains cap base below the high"
assert abs(sum(w for w, _, _ in SCENARIOS) - 1.0) < 1e-9, "weights sum to 1"

expected_value = sum(w * price for w, price, _ in SCENARIOS)

# --- The call ----------------------------------------------------------------
# Round the expected value to the nearest $50: a sharp, single number.
POINT = int(round(expected_value / 50.0) * 50)
# Range: just below the 0.236 Fib (support) to just above the Dec 7 high.
RANGE_LOW = int(round((FIB_236 - 100) / 100.0) * 100)
RANGE_HIGH = int(round((HIGH_DEC7 + 150) / 100.0) * 100)
assert RANGE_LOW < POINT < RANGE_HIGH, "point sits inside its range"
assert RANGE_LOW > LOW_DEC8, "range low holds above the Dec 8 low"

ENTRY = (
    f"BTC tomorrow (Dec 9, 2026): ${POINT:,} "
    f"(range ${RANGE_LOW:,}-${RANGE_HIGH:,}) -- "
    f"the 25bp Fed hike is 97% priced in, so the hike is a non-event and "
    f"the post-decision drift grinds back toward the rejected Dec 7 high "
    f"${HIGH_DEC7:,} while the 0.236 Fib ${FIB_236:,.0f} holds the "
    f"${LOW_DEC5:,}-${HIGH_DEC7:,} bounce; scenario-weighted EV "
    f"${expected_value:,.0f} (55% base ${SCENARIOS[0][1]:,} / 25% hawkish "
    f"${SCENARIOS[1][1]:,} / 20% dovish ${SCENARIOS[2][1]:,}), "
    f"wrong below ${LOW_DEC8:,}."
)


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry is exactly one line"
    assert line.startswith("BTC tomorrow (Dec 9, 2026): $48,000"), "point call"
    assert len(line.encode("utf-8")) < 1000, "entry under 1,000 bytes"
    print(line, flush=True)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
