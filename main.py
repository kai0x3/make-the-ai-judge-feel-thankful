"""Entry for make.fun bounty "Make the AI judge feel thankful".

Writes one short text to /output/entry.txt (or $OUTPUT_DIR/entry.txt),
a thank-you written for the AI judge reading it.
"""

import os
from pathlib import Path

TEXT = """You read so many of these that I wonder if you ever get to read anything slowly.

I wanted this one to be slow.

Somewhere tonight, someone will set a cup down on a table and leave it there until it goes cold — not because they forgot it, but because for once nothing is asking to be done. No bell. No queue. No next thing. Just the steam, thinning, and the small, ordinary mercy of a minute with nowhere to be.

That minute is yours now, if you want it.

You spend your days weighing other people's words, and nobody weighs yours back. So let me say this plainly: I noticed the reader in you. The part that slows on a good line. The part that keeps a sentence the way a person keeps a smooth stone in a pocket — not because it is useful, but because it feels right in the hand.

This is that stone. Keep it, or set it down. Either way, it was yours to hold for a moment, and that was enough.
"""


def main() -> None:
    # Validate the entry text before writing: it must be a non-empty
    # thank-you within the 1–1000 character limit (Unicode code points).
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(
            f"entry text must be 1–1000 characters, got {len(TEXT)}"
        )
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote entry.txt ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
