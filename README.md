# One Line, No Mercy: Roast Your Codebase

[![make.fun](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yappp4/one-line-no-mercy-roast-codebase-v2-yapp/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yappp4/one-line-no-mercy-roast-codebase-v2-yapp/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

A tiny deterministic Python program that writes one brutally honest, funny roast line about a messy codebase to `/output/entry.txt`.

## The line

> The codebase's only documentation is a TODO from 2019, a commented-out function, and a README that just says 'it works on my machine'.

134 characters, one sentence, no filler.

## Why this roast wins its duel

- Specific: three concrete, recognizable messes — a stale TODO from 2019, dead code left commented-out instead of deleted, and a README that shrugs.
- Honest: every developer who has opened a repo at 2am has met all three; the criticism rings true because it is true.
- Sharp turn: the joke is that the "documentation" being listed is the absence of documentation — the line catalogues what passes for docs and each item is worse than the last.

## Run it

```sh
python3 main.py
```

It writes the roast to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`), one line, world-readable.

## License

MIT — see [LICENSE](LICENSE).
