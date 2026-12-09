"""Write one funny, believable excuse for arriving late to entry.txt.

The excuse is a single sentence, kept well under the 140-character
gate. The output directory comes from MAKEFUN_OUTPUT_DIR when set:
an absolute path is used as-is, a relative path is resolved from
this file's directory (the repo root), and when unset we write to
./out. The directory is created if needed and is never deleted.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 I set my alarm for 7 PM instead of 7 AM, "
    "so I woke up to my boss's voicemail asking where I was."
)


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not raw:
        return Path(__file__).resolve().parent / "out"
    candidate = Path(raw)
    if candidate.is_absolute():
        return candidate
    return Path(__file__).resolve().parent / candidate


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
