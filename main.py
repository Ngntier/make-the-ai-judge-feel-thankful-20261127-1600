"""Gratitude, shown in one small hallway light.

Writes a single gratitude text (600-800 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Pure standard library, deterministic.
"""

import os

TEXT = (
    "Every night, the light outside 4B clicks on at half past eleven. "
    "Not the building's light -- the small warm one Mrs. Alvarez screws "
    "in herself, because the overhead fluorescent \"makes the corridor "
    "look like a hospital.\" She is seventy-nine, sleeps to the "
    "television's murmur, and has never once knocked on my door. She "
    "just leaves the light burning until she hears my key turn. Then "
    "click -- dark -- and the building exhales. I have never thanked "
    "her. I don't think she wants it. Some people don't hand you "
    "a gift. They hand you a way home in the dark. One day that light "
    "will stay dark, and I will miss its small square of yellow more "
    "than words. Until then, I am learning to keep my own light on "
    "-- for whoever comes up the stairs after me, arms full, hoping "
    "somebody thought of them."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path}: {len(TEXT)} chars")


if __name__ == "__main__":
    main()
