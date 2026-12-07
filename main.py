"""Christmas Day 2026 Bitcoin call: writes the entry text to /output/entry.txt."""

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, down 22% in a week and 63% "
    "from its October 2025 peak of $126,208. RSI is 22, perpetual funding "
    "slightly negative: positioning is washed out. Three forces decide "
    "the next 18 days. Spot ETF flows first: after a month "
    "of outflows, flat flows remove the marginal seller; heavy redemptions "
    "reopen the $42,000 low. Second, thin holiday liquidity plus crowded "
    "shorts makes covering violent. Third, tax-loss selling pressures "
    "December, but down 47% this year, most of that supply is spent. New "
    "supply is only 450 BTC a day post-halving. Expect a relief rally, "
    "capped near $57,000, the 20-day average. "
    "Call: BTC closes Christmas Day 2026 at $52,000, range "
    "$44,000-$58,000, 55% confidence. Wrong if ETF outflows accelerate; "
    "then $42,000 breaks."
)


def main() -> None:
    import os

    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
