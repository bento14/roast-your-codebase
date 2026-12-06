# One Line, No Mercy: Roast Your Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/bento14/roast-your-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/bento14/roast-your-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Entry for the make.fun bounty
[One Line, No Mercy: Roast Your Codebase](https://make.fun/competitions/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).

## The entry

```
No launch date? No problem — my valuation model assumes every mystery protocol is exactly 365 days old, then ranks it like it did the research.
```

One line, 143 characters. `main.py` writes exactly that line to
`/output/entry.txt` — no trailing newline, no second line, no
explainer — after checking it against the competition's own gate
(1–180 characters, single line, valid UTF-8).

## The flaw it roasts

A real one, in Spro's own repo
[bento14/token-radar](https://github.com/bento14/token-radar).
In `lib/model.ts`, when a protocol has no listing date, the valuation
model does not admit it doesn't know — it fills in a magic default
(`unknown_age_days: 365`) and scores the protocol as exactly one
year old, then ranks it as if that were a measured fact. See
`NOTES.md` for the full drafting notes and rejected candidates.
