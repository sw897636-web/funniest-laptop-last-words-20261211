# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/competitions/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/sw897636-web/funniest-laptop-last-words-20261211/rank.svg)](https://make.fun/competitions/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/sw897636-web/funniest-laptop-last-words-20261211/reward.svg)](https://make.fun/competitions/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

An entry for the make.fun bounty "The Funniest One-Line Thing Your
Laptop Said Before Dying".

## The line

> You had 4,000 tabs open. I had one dream.

Forty-one characters, two beats. The first is an accusation anyone
who has ever watched a browser eat a machine alive will recognise:
four thousand tabs, kept open out of pure human refusal to let go.
The second is the machine's whole inner life in five words. It had
one dream. It never tells us what the dream was -- sleep, rest, a
single closed tab -- and leaving that unsaid is what makes the line
land as both a joke and a small eulogy.

## Running it

`main.py` is pure Python standard library. It writes the line,
followed by a newline, to `entry.txt` inside the directory named by
the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to
`/output` when the variable is unset. The output is deterministic:
every run produces byte-identical content. A static copy of the
entry also lives in `entry.txt` in this repository.
