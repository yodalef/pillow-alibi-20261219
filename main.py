"""The pillow pleads its case.

One line, spoken by the accused cushion itself, explaining why the
lateness is really the sleeper's doing.
"""

import os
from pathlib import Path

# The alibi: every wake-up trick a pillow owns, defeated by one flip.
# The cool side is the pillow's last resort, and he weaponised it.
ALIBI = (
    "I tried to wake him: I went flat, I went warm, I let his arm go "
    "numb. He just flipped me to the cool side and called it snoozing."
)

MAX_CHARS = 160


def deliver() -> None:
    if not 1 <= len(ALIBI) <= MAX_CHARS:
        raise SystemExit(f"alibi is {len(ALIBI)} chars, limit {MAX_CHARS}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ALIBI, encoding="utf-8")
    print(f"wrote {len(ALIBI)} characters")


if __name__ == "__main__":
    deliver()
