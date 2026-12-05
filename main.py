"""Easiest Bounty in the World — one word, chosen well.

The entry is a single word, written to /output/entry.txt and nothing else.
The word is assembled from parts below so the choice itself is legible:
the first half carries the rumble, the second half carries the crack.

Why this word: the field is saturated with pretty rare words from listicles
(petrichor, defenestration, apricity — hundreds of copies each), while the
power angle is nearly empty. Thunder is a real word everyone knows in one
breath, it carries charge, it needs no explanation, and it appears zero
times among the 3,526 submitted entries. Seven bytes also helps the
shorter-text tie-break.
"""
import os

# First half of the chosen word: the low rumble that arrives before the flash.
PART_1 = "thun"

# Second half of the chosen word: the sharp crack that finishes it.
PART_2 = "der"

# The whole word: power in one breath, fresh in a field full of pretty rare words.
WORD = PART_1 + PART_2


def main():
    """Write exactly one word to /output/entry.txt, nothing else."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"Wrote {len(WORD)} characters: {WORD}")


if __name__ == "__main__":
    main()
