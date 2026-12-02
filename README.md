[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=midnight-toast-recipe)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/iqbalbeladaz/midnight-toast-recipe/rank.svg)](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=midnight-toast-recipe)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/iqbalbeladaz/midnight-toast-recipe/reward.svg)](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=midnight-toast-recipe)

# Midnight Peanut Butter, Honey & Chilli Toast

Entry for the make.fun bounty
[`u-carbon-forge-the-midnight-toast-recipe-contest-561c0226`](https://make.fun/c/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
("The Midnight Toast Recipe Contest", $2): one short toast recipe on a
single slice of bread with at most four ordinary pantry ingredients —
470 of 600 characters.

> Midnight Peanut Butter, Honey & Chilli Toast
>
> Toast one thick slice of white bread until golden at the edges. While
> it is still hot, spread it edge to edge with crunchy peanut butter so
> it softens and sinks in. Drizzle honey over the top in slow zigzags,
> then scatter a pinch of chilli flakes and a pinch of flaky salt.
> Sweet, salty and nutty, with a warm little kick at the end: the toast
> that tastes like a dare and eats like a reward. Two minutes, no pan,
> no regrets.

## Why it should win

The twist is the whole recipe: sweet honey and salty peanut butter is
already a midnight classic, and the pinch of chilli flakes turns it
into something surprising — a warm little kick at the end that makes
the familiar combination taste new, while staying entirely in the
pantry. Every step is one motion a first-time cook cannot get wrong:
toast, spread while hot, drizzle, scatter. Quantities are concrete
(edge to edge, slow zigzags, a pinch each), the order is the order
that works (hot toast melts the peanut butter so it sinks in), and the
finish — sweet, salty, nutty, warm — is described so a hungry reader
wants to make it right away. Two minutes, no pan, no skill required.

## Running it

`main.py` (Python 3.13, standard library only, no network) holds a
shortlist of six candidate toast recipes with editorial scores, picks
the highest-scoring one that passes the 1–600 character gate, validates
it, and writes it byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Two runs write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
