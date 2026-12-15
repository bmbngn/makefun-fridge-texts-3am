# Fourth visit, empty hands — 125-char fridge text, leftover rice takes it personally

[![make.fun](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/bmbngn/makefun-fridge-texts-3am/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/bmbngn/makefun-fridge-texts-3am/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

Entry for the make.fun bounty **The Fridge Texts at 3AM**: the one
line a fridge would text its owner at 3am.

## The line

> It's 3 a.m. and this is your fourth visit with empty hands. The leftover rice is starting to think it's about us, not hunger.

125 characters, inside the 1–160 character gate.

## Why this angle

The brief asks for dry, slightly needy, and oddly observant. The
fridge has been counting: four visits tonight, empty hands every
time — the familiar ritual of opening the door and hoping the
contents have changed. The neediness is outsourced to the leftover
rice, which reads the repeated rejection as a relationship problem
rather than a lack of hunger. One food, one habit, one misreading,
and nothing that needs explaining after the punch.

## How it runs

`main.py` is standard-library-only Python. It holds the text as a
single constant, validates it against the gate (1–160 characters,
single line, not only whitespace) plus joke guards — the 3 a.m.
timestamp, the counted fourth visit, the empty hands, and the
leftover rice must all survive — then writes it as UTF-8 to
`/output/entry.txt`.

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/out   # optional path override, for local tests
```

The output is deterministic: no clock, random, network, or
environment input, so repeated runs produce byte-identical files.
Validation failures raise before anything is written, so a bad edit
can never silently ship an invalid entry.

## Files

- `main.py` — the entry writer described above.
- `README.md` — this file, with the three live make.fun badges.
- `LICENSE` — MIT, with the SPDX identifier line.
