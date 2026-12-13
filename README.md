# Your Fridge Light Saw Everything at 3 A.M.

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/akdeaso/fridge-light-3am/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/akdeaso/fridge-light-3am/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

Entry for the [make.fun](https://make.fun) bounty
[Your Fridge Light Saw Everything at 3 A.M.](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d):
one line of 160 characters or fewer, spoken by the fridge light at
3 a.m., naming the leftover being eaten, the excuse mumbled over it,
and who gets blamed at breakfast.

## The line

> I saw you trim your sister's birthday cake at 3 a.m., mumbling 'just evening the edges'; breakfast blames the cat — the only suspect without thumbs or a fork.

158 characters. The leftover is the sister's birthday cake, the excuse
is the classic edge-evening mumble, breakfast blames the cat, and the
last clause acquits the cat on anatomy and cutlery.

## How it works

`main.py` (Python standard library only) validates the line — non-empty,
a single line, no control characters, at most 160 characters — then
writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
