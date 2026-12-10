#!/usr/bin/env python3
"""Write one short letter to /output/entry.txt: a letter to a friend who
has just made their first crypto mistake.

The letter is a constant, so the output is identical on every run.
"""

import os

LETTER = (
    "Hey. I know how that feels \u2014 that sick, stomach-drop moment when "
    "the number goes red and you realise the money is just gone, and the "
    "worst part is knowing you did it to yourself. I\u2019ve been there. "
    "Everyone who stays has. Here\u2019s the one thing I wish someone had "
    "told me after my first one: don\u2019t try to win it back tonight. "
    "That urge to fix it fast, to put more in and make it right \u2014 "
    "that\u2019s the second mistake, and it\u2019s the one that actually "
    "hurts. Close the app. Sleep on it. The money you lost is already "
    "spent. What you still get to keep is the lesson, and it\u2019s a cheap "
    "one compared to what most people pay to learn it. You just joined the "
    "club nobody wants to join \u2014 and everybody learns from."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
