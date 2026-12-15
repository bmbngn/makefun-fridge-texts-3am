#!/usr/bin/env python3
"""The Fridge Texts at 3AM entry writer.

Design notes (written for this entry, batch 20261215-0926):
- The brief wants an appliance that is dry, slightly needy, and
  oddly observant about the kitchen after midnight. The line
  therefore reports a counted habit instead of making a generic
  complaint about the door, the light, or expired food.
- The observation is the familiar 3 a.m. ritual of opening the
  fridge, staring, taking nothing, and returning later as if the
  contents might have changed. "Fourth visit with empty hands"
  turns that ritual into evidence the fridge has been keeping.
- Neediness arrives through the leftover rice, which is given the
  fridge's own insecurity: repeated rejection is read as a
  relationship problem ("about us") rather than a lack of hunger.
  That misreading is the surprise, and it needs no explanation.
- Every detail stays consistent. It is 3 a.m., the visits happened
  tonight, the hands are empty each time, and the rice is still
  inside waiting. No second food, person, or subplot competes
  with the one image the reader has to hold.
- The line is 125 characters, inside the sealed gate of 1 to 160
  characters, in two short sentences that read like one text.
  Nothing is padded to use the remaining budget.
- Output is deterministic: a single constant is validated and
  written on every run, with no clock, random, network, or
  environment input, so two grading runs produce identical bytes.
  Standard library only; an optional first argument overrides the
  output path so local tests can write under /tmp instead of the
  grading path /output/entry.txt.
"""

import sys
from pathlib import Path

ENTRY = (
    "It's 3 a.m. and this is your fourth visit with empty hands. "
    "The leftover rice is starting to think it's about us, not hunger."
)
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise ValueError with the reason.

    The checks mirror the sealed gate: UTF-8 text (guaranteed by
    writing with an explicit encoding), 1 to 160 characters, not
    only whitespace, and a single line. Further guards keep the
    joke intact: the 3 a.m. timestamp, the counted fourth visit,
    the empty hands, and the leftover rice must all survive any
    future edit, because the punch depends on each of them.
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
    for required in ("3 a.m.", "fourth visit", "empty hands", "leftover rice"):
        if required not in entry:
            raise ValueError(f"entry lost its anchor detail: {required!r}")
    if not entry.endswith("."):
        raise ValueError("fridge text should close cleanly with a period")
    return entry


def write_entry(path: str) -> Path:
    """Validate the constant and write it as UTF-8 with no newline."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate(ENTRY), encoding="utf-8")
    return target


def main(argv: list[str]) -> int:
    """Write to /output/entry.txt, or to argv[1] when one is given."""
    if len(argv) > 2:
        print("usage: main.py [output-path]", file=sys.stderr)
        return 2
    write_entry(argv[1] if len(argv) == 2 else DEFAULT_OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
