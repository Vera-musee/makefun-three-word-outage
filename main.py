#!/usr/bin/env python3
"""three-word-outage — one-line entry."""
import os
from pathlib import Path
# Exactly three words, then the parenthetical keeps it quiet.
LINE = 'Prod Is Sleeping (nobody tell marketing).'
assert 0 < len(LINE) <= 140 and "\n" not in LINE
assert LINE == LINE.strip()
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
