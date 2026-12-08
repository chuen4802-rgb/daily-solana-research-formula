"""Write the Daily Solana Research Formula entry to /output/entry.txt.

Stdlib only. No network access, no environment reads, no eval.
Output is fully deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "SOL DAILY 07:00 UTC + event triggers. 1 PULL (5-min cache): "
    "CoinGecko price/vol; Helius RPC TPS, failed-tx%; Birdeye DEX "
    "vol/pairs; Solscan validator stake/uptime; Dune active "
    "wallets/mints; LunarCrush sentiment. 2 SCORE z vs 30d mean. "
    "Flag |price|>=5%/1h; vol>=2x 7d avg; TPS<1500 or failed>15%; "
    "sentiment shift>=20pts/24h. 3 RANK GPT-4o 0-3, drop dupes. "
    "4 ALERT P0 Telegram instant; P1 Slack 18:00 digest; dedupe 4h, "
    "max 3/day/signal. 5 MODES quiet=one digest; volatile recheck "
    "15min, >10/h batch P1, P0 only. 6 FAIL retry 3x backoff; dead "
    "feed->#ops, mark stale, never silent."
)


def main():
    text = ENTRY + "\n"
    # Fail loudly, never silently: the gate is 1-600 characters.
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"entry length {len(text)} outside 1-600 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
