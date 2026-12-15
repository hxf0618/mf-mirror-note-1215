#!/usr/bin/env python3
# Revision: warmth first, roast last; the order is what makes the
# note feel like it came from someone who likes you.
"""The funniest one-line note to stick on a bathroom mirror.

Drafts several candidates, hand-scores each on scene / voice / twist,
and writes the best line under the 140-character cap to /output/entry.txt
(or prints it when /output does not exist, e.g. a local test run).
"""

import os
import sys

MAX_CHARS = 140

# (line, scene, voice, twist) -- scored by hand, 0-10 each.
# scene: recognisable morning-bathroom moment; voice: wit, warmth and a
# real person talking; twist: surprise that lands at the end.
CANDIDATES = [
    ("You look great. Also, we're out of toothpaste, so minty confidence is on you.", 8, 8, 7),
    ("Morning, handsome. Your toothbrush misses you. So does the floss. Mostly the floss.", 8, 8, 8),
    ("You're doing better than this mirror fog suggests. Coffee's on.", 7, 9, 7),
    ("Reminder: you're loved, you're late, and that hair is doing its own thing.", 9, 9, 8),
    ("Good morning. I hid the good towel because I believe in you and also revenge.", 8, 8, 8),
    ("You survived yesterday. Today's prize is clean socks and me not judging the singing.", 8, 9, 7),
    ("Hey. Brush, breathe, conquer. In that order — the world can wait two minutes.", 7, 9, 7),
    ("You're cute when you squint. Glasses are on the sink, hero.", 8, 9, 7),
]


def pick():
    eligible = [c for c in CANDIDATES if 1 <= len(c[0]) <= MAX_CHARS and c[0].strip()]
    if not eligible:
        raise ValueError("no candidate fits the character cap")
    return max(eligible, key=lambda c: c[1] + c[2] + c[3])[0]


def main():
    line = pick()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, cap is {MAX_CHARS}"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    else:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
