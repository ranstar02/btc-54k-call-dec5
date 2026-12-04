"""Bitcoin Price Call entrypoint.

Writes a single short BTC/USD forecast for 21:00 WIB, 5 Dec 2026
to /output/entry.txt, exactly as the make.fun harness expects.

Why the $54,000 call: BTC flushed from ~$60,000 to $50,903 on 3 Dec 2026
on NSA/CISA post-quantum cryptography warnings, leaving daily RSI at
17.7 (deeply oversold) and Fear & Greed at 13, with $2.6B liquidated —
yet accumulation wallets absorbed 85,000 BTC in 30 days. $54,000 was
the lower bound of the $54,000-$59,000 range that held every sell-off
since 2024; now broken, it is the natural resistance for a relief
bounce into the target hour, while fresh ETF outflows breaking $50,900
would open $48,000 instead.
"""

from pathlib import Path

# One definite price call for the target hour, with its case and its risk.
ENTRY_TEXT = (
    "BTC $54,000 at 21:00 WIB, 5 Dec 2026. The quantum-fear flush to "
    "$50,903 left RSI 17.7, deeply oversold while accumulation wallets "
    "absorbed 85,000 BTC in 30 days — a relief bounce to broken $54,000 "
    "support is the base case. Risk: fresh ETF outflows break $50,900, "
    "opening $48,000."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is the entry, byte for byte.
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
