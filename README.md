# One-Line Cheeseburger Recipe

[![make.fun · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/achields/one-line-cheeseburger-20261226/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/achields/one-line-cheeseburger-20261226/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A one-line McDonald's-style cheeseburger recipe for the Make.fun contest
[One-Line Cheeseburger Recipe](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27).

> Toast a soft bun; sear a thin salted beef patty, melt American cheese on
> top, add 2 pickles, diced onion, ketchup and mustard, wrap 1 min so it
> steams soft.

156 characters: the soft toasted bun, the thin salted patty, melted American
cheese, exactly two pickles, diced onion, ketchup and mustard — and the
signature finish, a brief wrap so the whole thing steams soft like the
classic.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, then verifies it is valid UTF-8,
a single line within the 160-character gate, and names every classic
ingredient, printing an `OK` line. Set `MAKEFUN_OUTPUT_DIR` to write
somewhere else, e.g. `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`.

## Files

- `main.py` — entry program (standard library only)
- `.makefun/owner.json` — entrant wallet
