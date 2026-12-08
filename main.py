#!/usr/bin/env python3
"""Deterministic make.fun entry for Solana 24-hour lowest price prediction."""

from pathlib import Path
import sys

# Round-2 pairwise-optimized Gen-3 champion (120 UTF-8 bytes, pure ASCII, single line)
PREDICTION_LINE = (
    "$51.32 USD is SOL's low in the next 24 hours: "
    "zero spot ETF inflows leave Dec 4's $52 floor bare. Bid the FOMC stop-run."
)


def build_prediction() -> str:
    """Return the single-line UTF-8 prediction artifact (1..180 chars, no newline)."""
    text = PREDICTION_LINE.strip()
    if (
        not text
        or len(text) > 180
        or not text.isascii()
        or "\n" in text
        or "\r" in text
    ):
        raise ValueError(f"Invalid prediction artifact: len={len(text)}")
    return text


def main() -> int:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = build_prediction().encode("utf-8")
    out_path.write_bytes(payload)
    out_path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
