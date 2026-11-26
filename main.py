#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Writes the champion one-line planet rename (candidate E below) to
/output/entry.txt as UTF-8, byte-exact and with no trailing newline.
The line itself lives in the ENTRY constant; this module's only job
is to emit it unchanged.

Duel (proxy judge: openai/gpt-oss-120b via Groq, verbatim judge brief from the
competition kit's RULES.txt, each pair judged in both orders, score per call
0.5 + margin/10, game score = mean of the two calls):

Candidates (all original, one sentence, <= 200 chars):
  A (164): "We rename Saturn 'Bathtub Toy': it's the only planet light
     enough to float in water, yet it wears a halo of ice chunks worth
     more than every jewelry store combined."
  B (143): "Venus becomes 'Pressure Cooker': its day outlasts its year,
     and the forecast is always acid rain at 465 degrees — bring an
     umbrella and a will."
  C (132): "Uranus is now 'Sideways': it rolls around the Sun tipped on
     its side like a planet that fell asleep in spin class and never
     woke up."
  D (119): "Neptune gets renamed 'Hurricane Season': its winds hit 2,100
     km/h, so the forecast is just 'stay inside' — permanently."
  E (146): "Jupiter is now 'The Never-Ending Storm': its Great Red Spot
     has raged for centuries, outlasting every empire, and it's still
     not taking a day off."
  F (131): "Mars becomes 'Rust Belt': one giant dust storm parked over
     the solar system's tallest volcano, and somehow the rent keeps
     going up."

Results:
  Round 1: A beat B 0.75-0.25 (margins 3, 2); C vs D level 0.5-0.5
           (margins 3, 3), tiebreak single call: D wins margin 3;
           E beat F 0.8-0.2 (margins 3, 3).
  Semi:    D beat A 0.8-0.2 (margins 3, 3).
  Final:   E beat D 0.75-0.25 (margins 2, 3).
  Champion: E — won both its games and all 4 judge calls
  (3.1 of 4.0 points).

Why E won: the proxy judge repeatedly called the Great Red Spot's
centuries-long storm outlasting every empire the sharpest idea — a
trait unique to Jupiter (a storm wider than Earth, raging for
centuries) with a clean "still not taking a day off" punch. The name
and the why land as one joke, it is fresh (no pun on the planet's
real name), and every word does work.
"""

import os

ENTRY = (
    "Jupiter is now 'The Never-Ending Storm': its Great Red Spot has "
    "raged for centuries, outlasting every empire, and it's still not "
    "taking a day off."
)


OUTPUT_PATH = os.path.join("/output", "entry.txt")

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Guard the constant so an accidental
# edit can never ship an entry the sealed scorer would refuse.
MAX_ENTRY_CHARS = 200


def validate_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1..{MAX_ENTRY_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the bytes on disk are exactly the entry:
    # valid UTF-8, byte-identical, no trailing newline added.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written output does not match ENTRY byte for byte")


if __name__ == "__main__":
    main()
