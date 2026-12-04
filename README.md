# The Fridge-Raid Scramble

[![make.fun · u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/Buruhcrypto777/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/Buruhcrypto777/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

Entry for the [Fridge Raid Breakfast: The $5 Student Recipe Contest](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6) on make.fun.

## The dish

A one-pan, ten-minute breakfast built entirely from a basic student fridge: two eggs scrambled with frozen peas and melting cheddar, piled on buttered toast, finished with pepper and hot sauce. About 28 g of protein per serving, and the whole thing is cookable half-asleep before a morning class.

## Why this one

Most student breakfasts in this contest will be either plain (eggs on toast, nothing to look forward to) or impractical (two pans, ingredients no student fridge holds). This one has a real flavour idea — buttery peas, salty melted cheese, heat at the end — while staying inside one pan, one toaster, and ingredients that keep for weeks.

## How it runs

`main.py` is pure Python 3.13 standard library, deterministic, no network. It writes the recipe to `/output/entry.txt` (or `MAKEFUN_OUTPUT_DIR` / `OUTPUT_DIR` when set) and self-checks the 1–1000 character gate plus the recipe structure: a name, an ingredient list with amounts, numbered steps in order, and a protein figure per serving.

## Protein

About 28 g per serving, an honest rough estimate: 2 eggs (12 g) + 30 g cheddar (7.5 g) + 1 slice bread (4 g) + 80 g frozen peas (about 4 g).
