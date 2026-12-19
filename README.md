# Running Totals, 20.0 Grams

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/qingwaUU/libre-kitchen-perfume-0951-dec17/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/qingwaUU/libre-kitchen-perfume-0951-dec17/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

> Libre-inspired kitchen perfume, 20.0 g: an original inspired-by blend, not the Libre formula.
> You need a 0.1 g scale, a dark spray bottle, perfumer's alcohol and fragrance oils. Tare the bottle once; add in order, checking the running total in brackets.
> Base: vanilla 0.4 g (0.4), white musk 0.3 g (0.7), cedar 0.2 g (0.9), ambergris accord 0.2 g (1.1).
> Heart: orange blossom 0.5 g (1.6), jasmine 0.2 g (1.8); lavender carries through here.
> Top: lavender 0.6 g (2.4), mandarin 0.3 g (2.7), petitgrain 0.2 g (2.9), blackcurrant 0.1 g (3.0).
> Pour in alcohol until scale reads 20.0 g (17.0 g added). Cap, shake 30 seconds, label, rest 7 days in the dark, shaking daily.
> Patch-test one drop inside elbow, wait 24 hours, use only if no redness or itching; keep from eyes and flames.

## Why it works

Most kitchen perfume recipes fail at the scale, not at the scent. If you re-tare before every oil, each weighing starts from zero and a slip is invisible until the bottle is finished and smells wrong. This card instead tares the dark spray bottle once and prints a running-total checkpoint in brackets after every addition, so the scale reading itself audits each step: 0.4, 0.7, 0.9, 1.1 through the base, 1.6 and 1.8 through the heart, then 2.4, 2.7, 2.9 and 3.0 through the top. A beginner who overshoots sees it immediately, at the one addition that went wrong, while it can still be understood and corrected. Every amount is a whole 0.1 g step, matching what an ordinary kitchen scale can actually resolve, and the additions run base first, then heart, then top, so the volatile top notes spend the shortest time sitting open before the bottle is capped.

The balance follows the familiar pyramid without copying any proprietary formula: this is an original inspired-by blend, not the Libre formula. Lavender is the largest share at 0.6 g and carries through into the heart, orange blossom at 0.5 g forms the floral centre, and vanilla at 0.4 g anchors the dry-down, with musk, cedar and an ambergris accord underneath and mandarin, petitgrain and blackcurrant brightening the opening. The ten oils sum to exactly 3.0 g, and alcohol is poured in until the scale reads 20.0 g, adding 17.0 g for a clean 15% strength with no rounding anywhere. A 7-day rest in the dark, shaken daily, lets the blend marry, and the card closes with a 24-hour patch test inside the elbow before any real use.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Running the program validates the entry before writing anything: it asserts the text fits the 800-character gate including the trailing newline, that all ten notes are named, that every gram amount is a whole tenth, that the oils sum to 3.0 g and the finished bottle to 20.0 g, and that each bracketed checkpoint matches the true cumulative sum at that step. It then writes the seven lines plus a trailing newline to `entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, which defaults to `/output`; if that directory cannot be created or written, it falls back to a local `output/` directory so the script still works when run by hand. The program uses only the Python 3 standard library and is fully deterministic: same input, same file, every time.

## License

MIT
