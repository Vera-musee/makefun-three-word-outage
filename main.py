#!/usr/bin/env python3
"""Three-word outage alert, parenthetical included."""
import os
from pathlib import Path

# Exactly three words, then keep marketing out of it.
LINE = "Prod Is Sleeping (nobody tell marketing)."
LIMIT = 140


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
