#!/usr/bin/env python3
"""The Daily Solana Research Formula - v2 entry.

The entry is a dense, executable daily research-and-alert spec,
600 characters at most, delivered to /output/entry.txt.
"""

from pathlib import Path

FORMULA = (
    "DAILY SOL RESEARCH LOOP - cron 06:00 UTC, sol_research.py v2.3, "
    "state in research.db. PULL: Pyth SOL/USD; Helius whale transfers "
    ">25,000 SOL; Birdeye pairs <24h old; Jupiter swap volume; Drift "
    "funding; Santiment social volume. SCORE 0-100: DEX volume >2.0x "
    "the 7d median +30; whale net inflow >$5M +25; holders +3%/24h "
    "+20; funding >0.05%/8h -15 (crowded longs). ACT >=70: Telegram "
    "alert with score breakdown. WATCH 45-69: 18:00 digest only. "
    "DEDUP: one alert per mint per 6h, max 3/day. FAIL-SAFE: any feed "
    "stale >10 min retries 3x, then pages ops and freezes alerts; "
    "API spend capped at $2/day."
)

DEST = Path("/output/entry.txt")


def publish() -> None:
    spec = FORMULA.strip()
    if len(spec) > 600 or not spec:
        raise ValueError(f"formula is {len(spec)} chars, cap is 600")
    DEST.write_text(spec, encoding="utf-8")


if __name__ == "__main__":
    publish()
