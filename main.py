"""Running Totals, 20.0 Grams -- a Libre-inspired kitchen perfume.

This program writes one short, printable recipe card to ``entry.txt``.
The blend is an original, inspired-by composition made at home; it is
not the proprietary Libre formula, and it does not claim to reproduce
that product.  It simply borrows the public note family that makes the
inspiration recognisable and rebuilds a beginner-friendly balance from
scratch, in plain grams, for a single 20.0 g spray bottle.

Ten fragrance oils cover the ten public notes: lavender, mandarin,
blackcurrant and petitgrain in the bright opening; orange blossom and
jasmine in the floral heart; and musk, vanilla, cedar and ambergris in
the warm base.  Every amount is a whole 0.1 g step, so an ordinary
0.1 g kitchen scale can weigh each addition exactly, with no fractions
to guess at and no rounding anywhere in the arithmetic.

The weighing method is the heart of the card.  You tare the empty dark
spray bottle once, then add each oil in the printed order and check
the running total shown in brackets after every addition.  Because the
scale keeps a cumulative reading, a beginner can spot a mistake at the
very step where it happens -- if the display does not match the
checkpoint, stop and fix that one addition -- instead of re-taring
eleven separate times and only discovering an error at the end.

Oils go in base first, then heart, then top.  The heavy base materials
tolerate sitting open in the bottle, while the volatile top notes are
added last so they spend the shortest time exposed to air before the
bottle is capped.  Lavender, at 0.6 g, is the largest single share and
carries through into the heart, which is why the card notes that
carry-over on the heart line.  Orange blossom follows at 0.5 g as the
floral centre, and vanilla at 0.4 g anchors the dry-down so the scent
settles warm rather than thin.

The ten oils sum to exactly 3.0 g.  Perfumer's alcohol is then poured
in until the scale reads 20.0 g in total, which means 17.0 g of alcohol
is added.  That is a 15% fragrance strength (3.0 / 20.0), a sensible
eau-de-parfum level for a kitchen blend, reached with exact numbers.

After capping and a 30-second shake, the bottle rests for 7 days in
the dark, shaken daily, so the oils marry into the alcohol instead of
smelling like separate ingredients floating in spirit.  Labelling the
bottle before the rest matters too: a week is long enough to forget
what an unmarked spray bottle holds.  Finally, the card insists on a
patch test: one drop inside the elbow, wait 24 hours, and use the
perfume only if there is no redness or itching, keeping it away from
eyes and flames throughout, since alcohol-based blends are flammable
and fragrance oils can irritate sensitive skin.
"""

import os


# The seven recipe lines, exactly as printed on the card.  Keeping them
# as a tuple makes the line structure explicit and lets validate() check
# the joined text against the length gate without surprises.
ENTRY_LINES = (
    "Libre-inspired kitchen perfume, 20.0 g: an original inspired-by blend, not the Libre formula.",
    "You need a 0.1 g scale, a dark spray bottle, perfumer's alcohol and fragrance oils. Tare the bottle once; add in order, checking the running total in brackets.",
    "Base: vanilla 0.4 g (0.4), white musk 0.3 g (0.7), cedar 0.2 g (0.9), ambergris accord 0.2 g (1.1).",
    "Heart: orange blossom 0.5 g (1.6), jasmine 0.2 g (1.8); lavender carries through here.",
    "Top: lavender 0.6 g (2.4), mandarin 0.3 g (2.7), petitgrain 0.2 g (2.9), blackcurrant 0.1 g (3.0).",
    "Pour in alcohol until scale reads 20.0 g (17.0 g added). Cap, shake 30 seconds, label, rest 7 days in the dark, shaking daily.",
    "Patch-test one drop inside elbow, wait 24 hours, use only if no redness or itching; keep from eyes and flames.",
)

# The full entry text: lines joined by single newlines, with no leading
# or trailing whitespace.  The trailing newline is added only when the
# file is written, and validate() accounts for it in the length check.
ENTRY = "\n".join(ENTRY_LINES)

# Grams in addition order: four base oils, two heart oils, four top
# oils, then the alcohol top-up.  The first ten values are the oils;
# the last value is the alcohol added to reach the final total.
GRAMS = (0.4, 0.3, 0.2, 0.2, 0.5, 0.2, 0.6, 0.3, 0.2, 0.1, 17.0)

# Cumulative oil totals after each of the ten oil additions.  These are
# the bracketed checkpoints printed on the card: after taring once, the
# scale should read exactly these values, step by step.
CHECKPOINTS = (0.4, 0.7, 0.9, 1.1, 1.6, 1.8, 2.4, 2.7, 2.9, 3.0)

# The ten public notes the blend is built around.  validate() checks
# that every one of them is actually named in the entry text, so the
# card can never silently drop a note during a future edit.
NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris",
)


def validate(entry):
    """Check the entry text and the recipe arithmetic; return entry.

    The checks mirror the promises the card makes to a beginner: the
    text fits the 800-character gate including its trailing newline,
    all ten notes are named, every amount is a whole tenth of a gram
    that a 0.1 g scale can weigh, the oils sum to 3.0 g, the finished
    bottle totals 20.0 g, and each printed checkpoint equals the true
    cumulative sum at that step.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert entry == entry.strip(), "entry must have no surrounding whitespace"
    # The file gets one trailing newline, so budget for it here.
    assert 1 <= len(entry) + 1 <= 800, "entry plus newline must fit in 800 chars"

    lowered = entry.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"

    for grams in GRAMS:
        # A whole tenth means grams * 10 is (within float tolerance)
        # an integer: 0.4 -> 4, 17.0 -> 170, and so on.
        assert abs(grams * 10 - round(grams * 10)) < 1e-9, (
            f"amount is not a whole 0.1 g step: {grams}"
        )

    oils = GRAMS[:10]
    assert abs(sum(oils) - 3.0) < 1e-9, "oils must sum to 3.0 g"
    assert abs(sum(GRAMS) - 20.0) < 1e-9, "total must be 20.0 g"

    # Walk the additions and confirm each checkpoint matches the
    # running total a scale would show after that step.
    running = 0.0
    for amount, checkpoint in zip(oils, CHECKPOINTS):
        running += amount
        assert abs(running - checkpoint) < 1e-9, (
            f"checkpoint {checkpoint} != cumulative {running}"
        )

    return entry


def output_dir():
    """Return a writable directory for entry.txt.

    The destination comes from the MAKEFUN_OUTPUT_DIR environment
    variable, defaulting to /output.  We try to create it and prove it
    is writable with a small probe file; if that fails for any reason
    (read-only filesystem, missing permissions, and so on), we fall
    back to a local ./output directory so the program still succeeds
    when run by hand outside the scoring environment.
    """
    candidate = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(candidate, exist_ok=True)
        probe = os.path.join(candidate, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return candidate
    except OSError:
        fallback = os.path.join(".", "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, and print it."""
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
