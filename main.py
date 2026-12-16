#!/usr/bin/env python3
"""The Fridge Texts at 3AM -- resubmit, batch 20261216-0926.

Why a new line: the first entry ("fourth visit with empty hands...
leftover rice... about us, not hunger", 125 chars) scored 0.324,
rank 4974/5163 in round 2 -- bottom decile. Diagnosis: it narrated
the single most obvious 3 a.m. ritual (open, stare, take nothing)
in polished, capitalised sentences, and its punch ("about us")
was a relationship metaphor thousands of entries could reach.
Per lessons L25/L42 the fix is not a cleverer version of the same
angle; it is a derivative angle with one true, concrete detail.

Candidates drafted this session and judged against each other:
1. "3:14 a.m. You put the empty juice carton back. I know, you
   know, and tomorrow-you is about to find out we both said
   nothing."  Strong accomplice angle, but the empty-carton gag
   is a stock household joke and nobody is caught in the act.
2. "The milk expired Tuesday. You've sniffed it three nights in
   a row like the answer might improve. It won't. I checked."
   The sniff test is real, yet expired-milk is the first food
   every entrant reaches for; the fridge stays a narrator.
3. "3:02. The peas are back on your knee. Third night this week.
   At this point they're not food, they're staff."  Original,
   but the peas-as-ice-pack ritual is narrower -- fewer readers
   have lived it, so relatability (half the brief) drops.
4. "You opened me, sighed, and ordered noodles. The chicken I've
   kept cold since Sunday heard that sigh."  Needy and specific,
   but the laugh is soft; it reads as a greeting card with a
   timestamp missing.
5. "3:11. Standing in my light eating pickles from the jar
   again. I won't tell the stove, but the tile saw everything."
   Close: a witnessed act plus an appliance triangle, though
   pickles-from-the-jar is a familiar cartoon image.
6. Chosen: shredded cheese straight from the bag. It is the
   least dignified, most confessed-to 3 a.m. behaviour there is,
   and staging it "door wide open, barefoot in my light" puts
   the owner literally caught in the fridge's own spotlight --
   the fridge is not commenting on the kitchen, it is the only
   witness, and it offers the one thing a witness can offer:
   silence. "won't tell the stove" makes the kitchen a small
   society with secrets, which is the needy, observant voice
   the brief asks for, in five words.
7. Rejected frames on sight: door-left-open alarm complaints,
   expired-food roll calls, "we need to talk" relationship
   openers, and any line where the fridge merely lists contents.
   A field of 5,163 already contains all of those.

Voice choices, deliberately unlike v1: lowercase texting register
(a fridge that texts would not capitalise like an essay), an
exact minute (3:07, not the round 3 a.m. of the brief), the
word "again" to imply a counted ritual without explaining it,
and three short beats -- evidence, verdict, mercy. 123 chars,
inside the sealed 1-160 gate, nothing padded to fill budget.
"""

import sys
from pathlib import Path

ENTRY = (
    "3:07 a.m. shredded cheese from the bag again, door wide open, "
    "barefoot in my light. i saw everything. won't tell the stove."
)
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise ValueError with the reason.

    Mirrors the sealed gate exactly: UTF-8 text, 1 to 160
    characters, not only whitespace. Extra guards protect the
    joke's load-bearing details against a careless future edit:
    the exact minute, the cheese-from-the-bag act, the barefoot
    staging in the fridge light, and the closing promise of
    silence to keep from the stove. If any anchor disappears,
    validation fails loudly instead of shipping a blander line
    under Force_Last, where the latest entry is the judged one.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not GATE_MIN_CHARS <= len(entry) <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; "
            f"gate allows {GATE_MIN_CHARS} to {GATE_MAX_CHARS}"
        )
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    for required in (
        "3:07 a.m.",
        "shredded cheese from the bag again",
        "barefoot in my light",
        "i saw everything",
        "won't tell the stove",
    ):
        if required not in entry:
            raise ValueError(f"entry lost its anchor detail: {required!r}")
    if not entry.endswith("."):
        raise ValueError("fridge text should close cleanly with a period")
    return entry


def write_entry(path: str) -> Path:
    """Validate the constant and write it as UTF-8, no newline.

    Deterministic by construction: a single constant, standard
    library only, no clock, random, network, or environment
    input, so repeated grading runs produce identical bytes.
    The parent directory is created because /output may not
    exist yet in a fresh grading container.
    """
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate(ENTRY), encoding="utf-8")
    return target


def main(argv: list[str]) -> int:
    """Write to /output/entry.txt, or to argv[1] for local tests."""
    if len(argv) > 2:
        print("usage: main.py [output-path]", file=sys.stderr)
        return 2
    write_entry(argv[1] if len(argv) == 2 else DEFAULT_OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
