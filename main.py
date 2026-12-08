"""Write one formula for make.fun's "Best AI Shorts Formula — Lock
Hook, Caption & Retention" bounty.

Standard library only. Fully deterministic: the same bytes on every run.

The formula must fit 280 characters while covering hook, caption
system, retention, repeatability and toolchain. It does it as one
compressed operating procedure: hook in 2 seconds with a broken
promise, captions in 3-word bursts, a cut every 1.5 seconds, end on a
question the next short answers, and repeat the same template daily
with one tool and one voice. Every clause is a rule an editor can
follow without interpretation. The revision adds the retention loop —
loop the last frame into the next hook — so the formula does not just
end on a question, it chains every short into the next one.
"""

import os
from pathlib import Path

LINE = (
    "Hook in 2s with a broken promise, caption in 3-word bursts, cut "
    "every 1.5s, end on a question the next short answers; loop the "
    "last frame into the next hook, same template daily, one tool, "
    "one voice."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-280")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
