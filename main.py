"""Monday Ate My Alarm — one funny excuse line.

Revision notes: the draft ("Sorry I'm late: my alarm went off, I dismissed
it like a cookie popup, then found my keys in the fridge next to the milk
I was holding instead.") spent its first clause on warm-up the joke didn't
need. Cut to "running late", dropped "then/next to", and ended on the milk
so the last image is the surprise: he's in traffic holding it.
"""

import os

LINE = (
    "Sorry, running late — I dismissed my alarm like a cookie popup, "
    "found my keys in the fridge, and I'm now in traffic holding the milk instead."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
