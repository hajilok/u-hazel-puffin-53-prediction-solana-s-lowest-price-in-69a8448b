#!/usr/bin/env python3
"""Deterministic make.fun entry for Solana 24-hour lowest price prediction."""

from pathlib import Path
import sys

# Initial Generation-1 draft candidate (pending pairwise judge tournament refinement)
PREDICTION_LINE = (
    "SOL 24h low: $54.82. Pre-FOMC de-risking and today's $39B 10Y Treasury auction "
    "crack the $58.64 floor, sweeping perp long stops beneath $55."
)


def build_prediction() -> str:
    """Return the single-line UTF-8 prediction artifact (1..180 chars, no newline)."""
    text = PREDICTION_LINE.strip()
    if not text or len(text) > 180 or "\n" in text or "\r" in text:
        raise ValueError(f"Invalid prediction artifact: len={len(text)}")
    return text


def main() -> int:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = build_prediction().encode("utf-8")
    out_path.write_bytes(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
