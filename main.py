#!/usr/bin/env python3
"""Entry for make.fun bounty "Your Car's One-Line Review of Your Driving" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = 'Two stars. Brakes like apologies: late, loud, and only after screaming. Would not be driven by this human again.'
def main():
    assert 1 <= len(TEXT) <= 120
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
