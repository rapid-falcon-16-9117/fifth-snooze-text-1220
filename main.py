#!/usr/bin/env python3
"""Write the fifth-snooze alarm-clock one-liner to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Fifth snooze, 7:45. I'm done ringing \u2014 I'm texting Dan before "
    "your 9:00: 'He's awake, he's just losing to a blanket.'"
)


def main() -> None:
    # Gate self-check: entry.txt must be a single line of 1-139 characters.
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 139, f"entry length {len(LINE)} outside 1-139"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
