#!/usr/bin/env python3.13
"""One-line Yelp review by a worn wallet rating its owner.

The brief itself names the crowded specifics (2am impulse buy,
unopened subscription, round-up savings), so this pool avoids
them as engines and uses what only the wallet's body knows:
receipts kept as padding, loyalty cards for closed shops, a
coin slot used as a junk drawer, being sat on through every
purchase decision. Scored on star voice, first person, counted
prop, dialogue, late turn; brief-named gags are penalised.
Winner to /output/entry.txt. Stdlib only, deterministic.
"""

import os
import re
from pathlib import Path

_POOL = [
    ("★★☆☆☆ Ambiance: back pocket, sat on through every decision. "
     "He keeps receipts from 2019 for padding and calls me "
     "'organised.' I am upholstered in evidence.", 10),
    ("★★☆☆☆ Service: eleven loyalty cards, four for shops that "
     "closed. He still presents me like a passport. Sir, two of "
     "these countries no longer exist.", 10),
    ("★★☆☆☆ He folds big bills around small ones so I look full "
     "at dinner, then pays by phone. I am not a wallet. I am a "
     "stage prop with stitching.", 9),
    ("★★☆☆☆ Host communication: 'we're saving this month,' said "
     "while unzipping me at a sneaker drop. The zipper has heard "
     "the speech. The zipper no longer believes.", 9),
    ("★☆☆☆☆ My coin pocket holds a button, a guitar pick and a "
     "key to nothing. He calls it 'the essentials.' I have seen "
     "the essentials. They open nothing.", 9),
    ("★★☆☆☆ He stuffs me until my seams file a complaint, then "
     "buys a slimmer wallet 'for travel.' I am the travel. I have "
     "been to the couch.", 8),
    ("★★☆☆☆ Ambiance: glovebox. Left there through a heatwave "
     "with one emergency twenty he forgot. I aged. The twenty "
     "appreciated. We are both vintage now.", 8),
    ("★★☆☆☆ Service: tapped against every reader like a drumstick, "
     "then blamed when the card inside declines. Sir, I am the "
     "envelope, not the letter.", 8),
    ("★★☆☆☆ He keeps a gym card in my front slot for motivation. "
     "It has never been scanned. I carry his intentions at full "
     "weight; they are the heaviest thing in me.", 8),
    ("★★☆☆☆ Host opens me, sighs theatrically, closes me, orders "
     "anyway. The sigh is my only performance review and I get it "
     "daily.", 7),
    ("★★☆☆☆ I contain three currencies, none of them local. He "
     "calls himself 'ready for anything.' Anything has not "
     "happened in four years.", 7),
    ("★★☆☆☆ Service: borrowed by his brother for a weekend in "
     "March. Returned lighter, with a parking ticket folded where "
     "my dignity was.", 7),
]

CANDIDATES = [line for line, _w in _POOL]
_WIT = dict(_POOL)
_CROWDED = ("2am", "2 a.m", "subscription", "round-up", "round up",
            "impulse", "broke", "empty", "lol")
_BODY = ("receipt", "loyalty", "zipper", "coin", "seam", "stitching",
         "pocket", "card", "bills", "glovebox")
_REGISTER = ("ambiance", "service", "host", "would not return")


def score(line):
    low = line.lower()
    points = 0
    if "★" in line:
        points += 16
    points += min(sum(1 for w in _REGISTER if w in low), 2) * 6
    if re.search(r"\b(i|i'm|me|my)\b", low):
        points += 10
    if re.search(r"\b\d+\b", line):
        points += 5
    if "'" in line:
        points += 6
    points += min(sum(1 for w in _BODY if w in low), 3) * 4
    points -= 25 * sum(1 for p in _CROWDED if p in low)
    turn = max(line.rfind(" — "), line.rfind(": "), line.rfind("; "),
               line.rfind(". "))
    if turn > len(line) * 0.55:
        points += 10
    if 150 <= len(line) <= 199:
        points += 8
    elif len(line) > 199:
        points -= 100
    points += _WIT.get(line, 5) * 3
    return points


def ranked():
    return sorted(CANDIDATES, key=lambda s: (-score(s), len(s), s))


def best_line():
    return ranked()[0]


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main():
    for candidate in CANDIDATES:
        assert 1 <= len(candidate) <= 199 and "\n" not in candidate
    line = best_line()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
