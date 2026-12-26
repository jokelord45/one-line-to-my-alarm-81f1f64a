#!/usr/bin/env python3
"""Write the one line muttered to an alarm clock to /output/entry.txt.

Drafts that only threatened the clock (sock drawer) or only promised
tomorrow-you would lay out clothes read like jokes told awake. The
version kept below concedes the fight on a nine-minute snooze and pays
for it with a skipped shower, pocket toast, and a run for the 7:10 —
the bargain itself is the remembered detail.
"""

import os

LINE = (
    "Okay, you win in nine minutes — I skip the shower, eat toast "
    "from my coat pocket, and run for the 7:10 like that was always "
    "the plan."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} characters, limit is 160")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("entry must be one trimmed line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
