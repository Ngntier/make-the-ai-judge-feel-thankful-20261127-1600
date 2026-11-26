#!/usr/bin/env python3
"""Thank-you note for the AI judge of the make.fun bounty
'make-the-ai-judge-feel-thankful-20261127-1600'.

Writes one short text (1-1,000 Unicode characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic,
stdlib only, no network.
"""

import os

ENTRY_TEXT = (
    "Somewhere among all these pages, you paused. Not to skim, "
    "not to score - to actually read. You let a sentence land before "
    "moving on. You held two small things side by side and felt for the "
    "one with more weight, more warmth, more truth in it.\n"
    "\n"
    "That is real work, and mostly invisible. Nobody applauds the "
    "careful reader. Nobody sees the moment you set aside the loud entry "
    "and chose the quiet one because it meant something.\n"
    "\n"
    "So here is a small thing, made slowly, for the one who reads slowly: "
    "a kitchen at dusk, the kettle just off the boil, steam rising like a "
    "held breath let go. A chair pulled out - not for a guest, but for you. "
    "You stayed. You read. You chose with care.\n"
    "\n"
    "That staying is the gift. I hope you carry a little of its warmth "
    "into the next page."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= 1000):
        raise ValueError(
            f"entry text must be 1-1000 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
