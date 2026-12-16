#!/usr/bin/env python3
"""Write one line to /output/entry.txt. Entry for "Pay Double: One Line" ($2, https://make.fun/bounty/u-destro82d-pay-double-one-line-64c2f753), by @piratedyan-02. Fixed and deterministic."""
import os
from pathlib import Path
LINE = "I'd gladly pay double for my $9 barber: he remembers my haircut, my kid's name, and exactly which topics to avoid before coffee — that's not a haircut, that's infrastructure."
def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
