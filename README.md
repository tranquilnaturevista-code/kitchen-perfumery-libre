# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/tranquilnaturevista-code/kitchen-perfumery-libre/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/tranquilnaturevista-code/kitchen-perfumery-libre/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Entry for the make.fun bounty [Kitchen Perfumery: An Inspired-by Libre Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e) ($2 pool, free to enter).

## What it does

`main.py` deterministically writes one short, original DIY perfume
recipe (inside the 1-800 character UTF-8 gate, no trailing newline)
to `/output/entry.txt`. The recipe is an inspired-by blend built
only from the public notes -- lavender, mandarin, blackcurrant and
petitgrain on top; lavender, orange blossom and jasmine in the
heart; musk, vanilla, cedar and ambergris in the base -- not the
proprietary formula. Every ingredient is weighed in grams on a
0.1 g kitchen scale: the note oils/accords sum to 6.0 g plus
24.0 g of perfumer's ethanol, a 30.0 g bottle at 20% oils.
Numbered steps cover mixing order (base, heart, then top), capping
and rolling, and a 14-day maceration with paper tests on days 7
and 14. The text closes with one patch-test note. The program
validates the text against the gate before writing it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

For a local test without touching `/output`, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/kitchen-perfumery-libre-out python3 main.py
```

## License

MIT - see [LICENSE](LICENSE).
