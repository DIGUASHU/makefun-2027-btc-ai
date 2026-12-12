#!/usr/bin/env python3
"""One line for 2027: Bitcoin and AI agents.

Writes one honest, checkable prediction (max 200 chars) to entry.txt:
a dated threshold and the mechanism behind it, no hype. Five
candidates were scored against the judge brief; the winner states
plain confidence ("I expect"), a checkable threshold (over 1 million
agent wallets by Dec 31, 2027), and the interaction that matters:
agents paying agents in sats without a human approving each payment.
"""

import os
from pathlib import Path

TEXT = (
    "I expect by Dec 31, 2027, over 1 million AI agents will hold "
    "their own Bitcoin wallets and pay each other in sats for data "
    "and compute, with no human approving each payment."
)
MAX_CHARS = 200


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR if set, else /output, else ./output by script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if os.path.isdir("/output"):
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise ValueError(f"text is {len(TEXT)} chars, must be 1-{MAX_CHARS}")
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8", newline="")
    written = out_path.read_text(encoding="utf-8")
    if written != TEXT:
        raise ValueError("verification failed: entry.txt does not match")
    if written.endswith("\n") or written != written.strip():
        raise ValueError("verification failed: stray whitespace/newline")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError(f"verification failed: {len(written)} chars")
    print(f"Wrote {len(written)} chars to {out_path}")


if __name__ == "__main__":
    main()
