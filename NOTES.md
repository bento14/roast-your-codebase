# Drafting notes — One Line, No Mercy: Roast Your Codebase

## How the judge decides

Pairwise, no ties, first differing criterion decides (margin 1–5),
criteria in this order:
1. Roasts a messy codebase in a single line built on a specific mess
   a developer would recognize.
2. Lands the joke: a sharp turn, an exact detail, an unexpected
   comparison, funny on first read.
3. Names a real, specific flaw instead of a vague insult, so the
   honesty stings and rings true.
4. Every word working, one line under 180 chars, no filler, no
   second sentence.
5. Reads cleanly: clear phrasing, controlled punctuation, no setup
   the reader has to decode.

So the winning line needs one real, verifiable flaw with an exact
number or name in it, plus a punch that turns on that detail. A
vague insult ("your code is spaghetti") loses at criterion 1 and 3
to any line that names something checkable.

## The real flaw

Target: bento14/token-radar (Spro's own repo, built for the $1,325
token-radar bounty). Inspected locally at ~/workspace/makefun/token-radar.

In lib/model.ts, the valuation model scores protocols partly on
maturity — older protocols rank higher. When a protocol has no
listing date, the model does not admit ignorance; it fills in a
magic default:

    unknown_age_days: 365        # MODEL constant, lib/model.ts
    const ageForModel = age ?? model.unknown_age_days;   # impliedValue()

A protocol whose launch date is unknown is scored as exactly one
year old and ranked as if that were a measured fact. The same file
also defaults unknown 7-day growth to 0 (`finite(protocol.change_7d, 0)`),
but the 365-day birthday is the sharper, more specific target: an
invented fact, dressed up as research, feeding a ranking.

## Candidate lines

Scored 1–5 against the judge's five criteria, in order.

| # | Line (chars) | 1 | 2 | 3 | 4 | 5 | Verdict |
|---|---|---|---|---|---|---|---|
| A | My token radar can't find a protocol's launch date, so it just declares it exactly 365 days old and ranks it anyway — due diligence by birthday. (144) | 5 | 4 | 5 | 4 | 4 | Strong, but the closing joke ("due diligence by birthday") is a label, not a hit. |
| B | No launch date? No problem — my valuation model assumes every mystery protocol is exactly 365 days old, then ranks it like it did the research. (143) | 5 | 5 | 5 | 5 | 5 | **WINNER** — exact detail (365 days), sharp turn ("like it did the research"), one sentence, every word working. |
| C | Our model has one answer for every protocol with no launch date: congratulations, you're exactly 365 days old, now here's your rank. (132) | 5 | 4 | 5 | 4 | 4 | Good, but "congratulations" softens the sting; the punch lands on the rank, not the dishonesty. |
| D | The radar values protocols it knows nothing about by assuming each one is exactly a year old — my due diligence is just a birthday candle. (138) | 4 | 4 | 4 | 4 | 4 | "A year old" loses the exact 365-day detail; the candle image is cute, not brutal. |
| E | My codebase's idea of research: if a protocol has no launch date, declare it exactly 365 days old and rank it with a straight face. (131) | 5 | 4 | 5 | 4 | 4 | Solid, but "with a straight face" is weaker than B's "like it did the research", which accuses the model of pretending. |
| F | My valuation model never met a protocol it couldn't age: no launch date means you're exactly 365 days old, here's your rank, happy birthday. (140) | 5 | 4 | 5 | 3 | 4 | "Happy birthday" is filler after the punch; the line keeps going past its own joke. |

Winner: B. It names the exact flaw (unknown launch date → assumed
exactly 365 days old), the exact mechanism (valuation model), and
the consequence (ranked anyway), and the final clause turns the
knife: the model behaves as if it did research it never did.
