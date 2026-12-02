#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest.

Entry for the make.fun bounty
u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.

The program holds a shortlist of toast recipes written for the bounty
brief — one slice of bread, at most four ordinary pantry ingredients,
steps a first-time cook can follow in minutes — scores each one with a
small editorial rubric, and writes the best-scoring valid text (1-600
characters, not only white space) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The rubric is deliberately simple and fully deterministic: every
candidate carries an editorial score assigned when it was written, and
the program only ever picks the highest-scoring candidate that passes
the gate. Two runs therefore write byte-identical output.

Python 3.13, standard library only, no network, no environment secrets.
"""

import os
import sys

MAX_CHARS = 600

# Each candidate: the recipe itself and an editorial score out of 10,
# judged on the bounty brief: one slice of bread, at most four ordinary
# pantry ingredients, mouthwatering, a clever twist, genuinely easy for
# a first-time cook, with quantities and step order that make the toast
# come out right.
CANDIDATES = [
    {
        "text": (
            "Midnight Peanut Butter, Honey & Chilli Toast\n"
            "\n"
            "Toast one thick slice of white bread until golden at the "
            "edges. While it is still hot, spread it edge to edge with "
            "crunchy peanut butter so it softens and sinks in. Drizzle "
            "honey over the top in slow zigzags, then scatter a pinch of "
            "chilli flakes and a pinch of flaky salt. Sweet, salty and "
            "nutty, with a warm little kick at the end: the toast that "
            "tastes like a dare and eats like a reward. Two minutes, no "
            "pan, no regrets."
        ),
        "score": 9.5,
        "note": (
            "Winner: the cleverest twist of the shortlist — sweet honey "
            "and salty peanut butter with a chilli kick is a surprising "
            "combination that still lives entirely in the pantry, and "
            "every step is one motion a first-time cook cannot get wrong. "
            "Four ingredients (peanut butter, honey, chilli flakes, "
            "flaky salt), one slice, vivid quantities and order."
        ),
    },
    {
        "text": (
            "Midnight Honey-Butter Cinnamon Toast\n"
            "\n"
            "Toast one thick slice of white bread until golden and crisp. "
            "While it is still steaming, spread on salted butter thick "
            "enough to melt into every crumb. Drizzle honey so it pools "
            "in the cracks, then dust with cinnamon and a pinch of flaky "
            "salt. Crunchy outside, buttery and warm inside, sweet with "
            "a salty edge: the toast you eat standing over the sink at "
            "1 a.m., wondering why it tastes this good. Two minutes, one "
            "plate."
        ),
        "score": 9.0,
        "note": (
            "Very strong and the most universally craveable, but the "
            "honey-butter-cinnamon combination is a familiar one, so it "
            "loses the inventiveness point to the chilli twist."
        ),
    },
    {
        "text": (
            "Midnight Nutella-Banana Toast\n"
            "\n"
            "Toast one thick slice of white bread until golden. While it "
            "is still hot, spread Nutella edge to edge so it turns glossy "
            "and soft. Lay on thin banana slices, drizzle with honey, and "
            "finish with a pinch of flaky salt. Warm, chocolatey, "
            "caramel-sweet banana on crunch, and the salt makes the "
            "chocolate taste twice as rich. Eat at once, while the "
            "Nutella is still melting. Three minutes, zero skill required."
        ),
        "score": 8.5,
        "note": (
            "Rich and vivid, and the salt-on-chocolate trick is a real "
            "twist, but Nutella plus banana is a well-worn pairing."
        ),
    },
    {
        "text": (
            "Midnight Cinnamon-Sugar Cloud Toast\n"
            "\n"
            "Toast one thick slice of white bread until golden. Butter it "
            "generously while it is still hot, then shower it with "
            "cinnamon sugar and a tiny pinch of salt. The sugar melts "
            "into the butter and crackles as it cools, and the salt "
            "sharpens the cinnamon. It tastes like the crust of a churro "
            "crossed with breakfast. Eat it warm, over the sink, in two "
            "minutes flat: no pan, no mess, no waiting."
        ),
        "score": 8.0,
        "note": (
            "Charming and the easiest of all, but cinnamon sugar toast is "
            "a childhood classic rather than an invention."
        ),
    },
    {
        "text": (
            "Midnight Garlic-Chilli Butter Toast\n"
            "\n"
            "Toast one thick slice of white bread until golden. While it "
            "is still hot, spread it with salted butter, then dust with "
            "garlic powder and a pinch of chilli flakes. The butter "
            "melts, the garlic turns warm and savoury, and the chilli "
            "gives a slow glow at the back of your throat. Crunchy, "
            "buttery, a little bit dangerous: the savoury midnight toast "
            "that tastes like the best thing on a snack-bar menu at "
            "1 a.m. Two minutes, one knife, no pan."
        ),
        "score": 7.5,
        "note": (
            "The savoury entry: a real twist, but garlic powder on toast "
            "reads drier and less mouthwatering than the sweet entries."
        ),
    },
    {
        "text": (
            "Midnight Jam & Cream Cheese Toast\n"
            "\n"
            "Toast one thick slice of white bread until golden and crisp. "
            "Spread it thick with cream cheese while it is still warm, "
            "then spoon over strawberry jam and drizzle with honey. "
            "Cool, creamy, sweet and just a little tangy, with the warm "
            "crunch of the toast underneath. It tastes like cheesecake "
            "that took two minutes to make. Eat it straight away, before "
            "the jam slides off. No pan, no skill, no regrets."
        ),
        "score": 7.0,
        "note": (
            "Pleasant and easy, but jam on cream cheese is the least "
            "inventive combination of the shortlist."
        ),
    },
]


def is_valid(text):
    """Gate: UTF-8 text of 1 to 600 characters, not only white space."""
    return 1 <= len(text) <= MAX_CHARS and text.strip() != ""


def pick():
    """Highest-scoring candidate that passes the gate."""
    valid = [c for c in CANDIDATES if is_valid(c["text"])]
    if not valid:
        raise SystemExit("no gate-valid candidate")
    return max(valid, key=lambda c: c["score"])


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    best = pick()
    text = best["text"]
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path} (score {best['score']})")


if __name__ == "__main__":
    main()
