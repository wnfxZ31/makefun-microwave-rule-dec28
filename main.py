#!/usr/bin/env python3
"""Writes one ultra-polite rule to tape onto a shared office microwave.

The twist: leftover soup splatter is framed as a colleague about to gain
tenure, so the plea stays warm while naming the classic grievance.
Stdlib only.
"""
import os
from pathlib import Path

LINE = (
    "Please, if your soup redecorates the ceiling, kindly wipe it before "
    "it becomes our longest-serving team member."
)
MAX_CHARS = 160


def main() -> None:
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= MAX_CHARS, f"char gate failed: {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert "Please" in LINE and "kindly" in LINE, "rule must stay ultra-polite"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    print(f"Wrote {out_path}: {len(LINE)} chars (cap {MAX_CHARS})")
    print(LINE)


if __name__ == "__main__":
    main()
