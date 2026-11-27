"""One Emoji, One Dream Vacation.

Writes a single emoji to entry.txt: the dream trip, wordless.

The pick: a penguin. Not a beach, not an island. An Antarctica
expedition, the farthest postcard there is. A stranger sees the ice,
the cold, the end of the map, and the one animal that lives there
year round. Everyone else sends a beach. This is the trip almost
nobody gets to take, and the emoji says it in one glance.

Candidate tournament (specificity / surprise / freshness, 1-5):
  beach      1 / 1 / 1 =  3  generic, drowns in the field
  island     3 / 2 / 2 =  7  the obvious dream, everyone sends it
  mountain   3 / 2 / 2 =  7  same problem, colder
  hut        4 / 3 / 3 = 10  overwater bungalow, specific but safe
  volcano    4 / 4 / 4 = 12  Hawaii dawn, reads as danger to some
  canoe      4 / 4 / 4 = 12  misty lake at dawn, quiet but small
  flamingo   4 / 5 / 4 = 13  Caribbean wit, still just a vibe
  penguin    5 / 5 / 5 = 15  Antarctica: one place, one animal,
                             the farthest trip on the map
"""

import os

EMOJI = "\U0001F427"  # penguin: Antarctica, the dream trip to the end of the world


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
