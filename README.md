# u-cukimbekk-the-daily-solana-research-formula-6210d10f-v2

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/jewellrydev/u-cukimbekk-the-daily-solana-research-formula-6210d10f-v2/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/jewellrydev/u-cukimbekk-the-daily-solana-research-formula-6210d10f-v2/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

DAILY SOL RESEARCH LOOP - cron 06:00 UTC, sol_research.py v2.3, state in research.db. PULL: Pyth SOL/USD; Helius whale transfers >25,000 SOL; Birdeye pairs <24h old; Jupiter swap volume; Drift funding; Santiment social volume. SCORE 0-100: DEX volume >2.0x the 7d median +30; whale net inflow >$5M +25; holders +3%/24h +20; funding >0.05%/8h -15 (crowded longs). ACT >=70: Telegram alert with score breakdown. WATCH 45-69: 18:00 digest only. DEDUP: one alert per mint per 6h, max 3/day. FAIL-SAFE: any feed stale >10 min retries 3x, then pages ops and freezes alerts; API spend capped at $2/day.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=irene-adler&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
