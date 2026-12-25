#!/usr/bin/env python3
"""One Percent, One Last Line — make.fun entry.

Writes one dramatic, funny final line from a smartphone clinging to
1 percent battery to /output/entry.txt.

The joke is built on escalation: the owner ignored the phone at 20%,
10% and even 5%, so its dying words are the four most satisfying words
an ignored warning can end on — "I told you so." The punch sits at the
very end, the voice is unmistakably the phone's, and no word is wasted.
"""

import os

LINE = (
    "You ignored me at 20%, 10%, even 5% \u2014 "
    "now at 1%, my dying words are: I told you so."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line must be 1-159 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
