#!/usr/bin/env python3
"""Ten Oils, Whole Tenths.

An original inspired-by Libre recipe for a beginner, written from
scratch for one 20.0 gram spray bottle. It is an inspired-by blend,
not the proprietary formula and not a claim about what any branded
perfume contains.

The design rule is measurability. There are exactly ten oils, one
for each of the public notes the recipe is inspired by, and every
amount is a whole 0.1 gram step: no hundredths, no drops, no
percentages to convert. A basic kitchen scale that reads to a tenth
of a gram can weigh every line exactly as written, which is the
difference between a recipe a beginner admires and one a beginner
actually finishes.

The ten oils, in the order they are weighed:
  top:   lavender, mandarin, blackcurrant, petitgrain
  heart: orange blossom, jasmine (lavender carries into here)
  base:  musk accord, vanilla, cedar, ambergris accord
Lavender is weighed once, at 0.6 g, the largest amount in the
bottle. Libre is a lavender perfume before it is anything else, so
lavender opens the blend and is still present in the heart; one
weighing says that more simply than two lavender materials would.
Orange blossom at 0.5 g is the second voice, mandarin at 0.4 g
keeps the top bright, and musk accord at 0.4 g is the largest base
note so the dry-down stays clean and close to skin. Blackcurrant
and ambergris accord are 0.1 g accents: enough to darken the top
and warm the base, not enough to swamp a first attempt.

The arithmetic is deliberately plain. The oils sum to 3.0 g, the
perfumer's alcohol is 17.0 g, and the bottle totals 20.0 g, so the
fragrance strength is fifteen percent with no rounding anywhere.
There is no added water, because water stirred into an alcohol
perfume can turn it cloudy, and there is no decanting step, because
the blend is mixed in the spray bottle it will be used from. The
one technique the method teaches is taring: bottle on the scale,
tare, add an oil, tare again. Eleven weighings done that way cannot
drift, because each amount is read fresh from zero.

Maceration is seven days in the dark, shaking daily, with the date
written on a label so the week is easy to count. A patch test
inside one elbow, waited out for twenty-four hours, comes before
the perfume is worn.

Running this module validates the entry against the gate (UTF-8
text of 1 to 800 characters), checks that all ten note names appear
and that the gram amounts sum to the stated total, then writes the
entry to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output, with
a local output/ fallback if that directory is unwritable). It uses
only the Python standard library and is deterministic. Safe to run
repeatedly: every run rewrites the same six lines, because a recipe
that changes between readings is not a recipe at all.
"""

import os

ENTRY_LINES = (
    "Original inspired-by Libre recipe for a beginner, not the "
    "proprietary formula: one 20.0 g spray bottle, every amount a "
    "whole 0.1 g step for a kitchen scale.",
    "Top: lavender oil 0.6 g (carries into the heart), mandarin oil "
    "0.4 g, blackcurrant oil 0.1 g, petitgrain oil 0.2 g.",
    "Heart: orange blossom oil 0.5 g, jasmine oil 0.3 g.",
    "Base: musk accord oil 0.4 g, vanilla oil 0.2 g, cedar oil "
    "0.2 g, ambergris accord oil 0.1 g.",
    "Method: bottle on the scale; tare, add each oil, taring "
    "between oils. Add perfumer's alcohol 17.0 g (3.0 g oils, "
    "20.0 g total), cap, shake 30 seconds. Label the date; rest "
    "7 days in the dark, shaking daily.",
    "Patch test: dab inside one elbow, wait 24 hours; do not wear "
    "it if skin reddens or itches.",
)

ENTRY = "\n".join(ENTRY_LINES)

# Eleven weighed quantities in entry order: the ten oils, then the
# perfumer's alcohol. Every value is a whole tenth of a gram.
GRAMS = (
    0.6, 0.4, 0.1, 0.2,
    0.5, 0.3,
    0.4, 0.2, 0.2, 0.1,
    17.0,
)

NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris",
)

MAX_CHARS = 800


def validate(entry):
    """Check the entry against the gate and the recipe's own rules.

    The file must be UTF-8 text of 1 to 800 characters including
    the trailing newline. All ten note names must appear, every
    gram amount must be a whole tenth, the oils must sum to 3.0 g
    and the whole bottle to 20.0 g. Returns the entry unchanged;
    raises AssertionError with a clear message on any failure.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert entry == entry.strip(), "no surrounding whitespace"
    assert 1 <= len(entry) + 1 <= MAX_CHARS, (
        f"entry plus newline must be 1-{MAX_CHARS} characters, "
        f"got {len(entry) + 1}"
    )
    lowered = entry.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    for grams in GRAMS:
        assert abs(grams * 10 - round(grams * 10)) < 1e-9, (
            f"not a whole tenth: {grams}"
        )
    assert abs(sum(GRAMS[:10]) - 3.0) < 1e-9, "oils must sum to 3.0 g"
    assert abs(sum(GRAMS) - 20.0) < 1e-9, "bottle must total 20.0 g"
    return entry


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If that
    directory cannot be created or written, falls back to a local
    output/ directory under the current working directory.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate, then write the entry and print it.

    Validation runs before any file is touched, so a bad entry can
    never leave a stale or partial output file behind.
    """
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
