"""Thirty Grams, Base First.

An original kitchen-perfumery recipe inspired by Libre, written from
scratch for a single 30.00 gram bottle. It is an inspired-by blend,
not a proprietary formula, not a copy of any commercial product, and
not a claim about what any branded perfume contains. Every quantity
below was chosen for this entry so that a home maker with a small
scale, a glass vial, and patience can reproduce the same bottle.

Gram math, checked before any ingredient is named in the entry:
  base notes:  0.10 + 0.20 + 0.30 + 0.60 = 1.20 g
  heart notes: 0.60 + 0.90 + 0.60        = 2.10 g
  top notes:   0.60 + 0.30 + 0.90 + 1.20 = 3.00 g
  fragrance total: 1.20 + 2.10 + 3.00    = 6.30 g
  6.30 g is exactly 21 percent of 30.00 g, a strong but wearable
  concentration that still leaves room for the carrier to breathe.
  perfumer's alcohol: 21.00 g
  distilled water:     2.70 g
  grand total: 6.30 + 21.00 + 2.70 = 30.00 g exactly.
No rounding is hidden anywhere: each ingredient is a multiple of
0.10 g, so a scale reading to 0.01 g can verify every step, and the
tuple assertion in this file re-adds all thirteen quantities.

Why base first? The heaviest, least volatile materials go into the
vial first so they can dissolve and anchor the blend before the
brighter materials arrive. Ambroxan gives a warm ambergris-like
glow, cedarwood adds dry structure, vanilla absolute softens the
edges, and ambrette brings a clean skin musk. Heart notes follow:
jasmine absolute for floral depth, neroli for orange-blossom light,
and lavender absolute for a rounder, sweeter floral body. Top notes
come last among the fragrance oils because they are the most
volatile: petitgrain for green citrus leaf, blackcurrant bud for a
dark fruity spark, mandarin for juicy brightness, and lavender
essential oil for the fresh aromatic opening.

Lavender appears twice on purpose. Lavender absolute in the heart
is denser and more floral, while lavender essential oil in the top
is brighter and more herbal; using both lets the same plant speak
at two moments in the dry-down instead of flattening into one note.

Maceration rationale: fourteen days in a dark cupboard lets the
oils marry in alcohol while light and heat are kept away. Gentle
daily shaking for the first week redistributes any layering without
whipping in air. Distilled water is stirred in only after that
rest, then the blend sits forty-eight hours so sediment can settle
before decanting into a spray bottle, leaving residue behind.

Safety is part of the recipe, not an afterthought. A patch test --
one spray on the inner elbow, wait twenty-four hours, do not use
if it itches or reddens -- comes before wearing it. Keep the blend
away from eyes, broken skin, and flames, because alcohol-based
perfume is flammable and concentrated absolutes can irritate skin.

This program only writes the entry text. It uses the Python 3
standard library, creates /output if needed, asserts the gate
limits (1 to 798 characters, no newline, at most 800 UTF-8 bytes
including the trailing newline), and writes ENTRY plus a newline
to /output/entry.txt.

A final kitchen note: label the vial with the date it was mixed,
because fourteen days is easy to miscount once the cupboard door
closes, and the blend rewards the maker who waits the full rest.
"""

import os

ENTRY = (
    "Libre-inspired, original kitchen blend — one 30.00 g bottle. "
    "Weigh into a glass vial, base first: ambroxan (ambergris accord) 0.10 g, "
    "cedarwood 0.20 g, vanilla absolute 0.30 g, ambrette (musk) 0.60 g; "
    "heart: jasmine absolute 0.60 g, neroli (orange blossom) 0.90 g, "
    "lavender absolute 0.60 g; top: petitgrain 0.60 g, "
    "blackcurrant bud absolute 0.30 g, mandarin 0.90 g, "
    "lavender essential oil 1.20 g. Add perfumer's alcohol 21.00 g, cap, "
    "shake 30 seconds. Macerate 14 days in a dark cupboard, shaking gently "
    "daily for the first week. Stir in distilled water 2.70 g, rest 48 hours, "
    "then decant into a spray bottle, leaving any sediment behind. "
    "Patch test: one spray on the inner elbow, wait 24 hours, and do not use "
    "if it itches or reddens; keep away from eyes, broken skin and flames."
)

# Thirteen weighed quantities in entry order: base, heart, top,
# perfumer's alcohol, then distilled water.
GRAMS = (
    0.10, 0.20, 0.30, 0.60,
    0.60, 0.90, 0.60,
    0.60, 0.30, 0.90, 1.20,
    21.00,
    2.70,
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 798
    assert "\n" not in ENTRY
    assert len((ENTRY + "\n").encode("utf-8")) <= 800
    assert abs(sum(GRAMS) - 30.00) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
