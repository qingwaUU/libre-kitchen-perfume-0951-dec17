# Ten Oils, Whole Tenths

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/qingwaUU/libre-kitchen-perfume-0951-dec17/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/qingwaUU/libre-kitchen-perfume-0951-dec17/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

> Original inspired-by Libre recipe for a beginner, not the proprietary formula: one 20.0 g spray bottle, every amount a whole 0.1 g step for a kitchen scale.
> Top: lavender oil 0.6 g (carries into the heart), mandarin oil 0.4 g, blackcurrant oil 0.1 g, petitgrain oil 0.2 g.
> Heart: orange blossom oil 0.5 g, jasmine oil 0.3 g.
> Base: musk accord oil 0.4 g, vanilla oil 0.2 g, cedar oil 0.2 g, ambergris accord oil 0.1 g.
> Method: bottle on the scale; tare, add each oil, taring between oils. Add perfumer's alcohol 17.0 g (3.0 g oils, 20.0 g total), cap, shake 30 seconds. Label the date; rest 7 days in the dark, shaking daily.
> Patch test: dab inside one elbow, wait 24 hours; do not wear it if skin reddens or itches.

## Why it works

Exactly ten oils, one for each of Libre's public notes, each named
in plain words a beginner can shop for: lavender, mandarin,
blackcurrant and petitgrain on top; orange blossom and jasmine in
the heart, with the lavender carrying through; musk accord,
vanilla, cedar and ambergris accord in the base. Lavender is the
largest amount (0.6 g) because the inspiration is a lavender
perfume first, orange blossom (0.5 g) is the second voice, and
blackcurrant and ambergris accord are 0.1 g accents that darken
and warm without swamping a first blend.

Every amount is a whole 0.1 g step, so a basic kitchen scale can
weigh each line exactly as written — no hundredths, no drops, no
percentages to convert. The oils sum to 3.0 g and the perfumer's
alcohol is 17.0 g, for a 20.0 g bottle at fifteen percent strength
with no rounding anywhere. Taring between oils means each of the
eleven weighings is read fresh from zero and cannot drift. There
is no added water to cloud the blend and no decanting: it is mixed
in the spray bottle it will be used from, rested seven days in the
dark, and patch-tested inside one elbow for twenty-four hours
before it is worn. This is an original inspired-by kitchen blend,
not a proprietary formula.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Running `main.py` validates the entry against the 800-character
gate, checks that all ten note names appear and that the gram
amounts sum to 20.0 g, writes it (with a trailing newline) to
`entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`, with a
local `output/` fallback if that directory is unwritable), and
prints it to standard output. It uses only the Python standard
library, so there is nothing to install, and the script is
deterministic and safe to run repeatedly: every run rewrites the
same six lines, because a recipe that changes between readings is
not a recipe at all.

## License

MIT
