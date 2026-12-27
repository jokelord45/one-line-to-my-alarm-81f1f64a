#!/usr/bin/env python3
"""Write one line muttered to an alarm clock to /output/entry.txt."""

import os
from pathlib import Path

# Revision 2: keep the snooze math (nine slept, seven run back, so only
# two minutes late) but drop the awake-sounding punchline. End on the
# classic half-asleep lie instead: in bed by nine tonight, no phone.
LINE = (
    "Nine more minutes, then I run for seven — that's only two minutes "
    "late, and tonight I'm in bed by nine, no phone, I swear."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)

    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
