# The Funniest Thing Your Washing Machine Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![make.fun rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/bexjeh/funniest-washing-machine/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![make.fun reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/bexjeh/funniest-washing-machine/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

One short line, 280 characters or fewer, in which a washing machine says the
funniest thing it would say — entered in the [make.fun bounty "The Funniest
Thing Your Washing Machine Would Say"](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3).

## Entry

> That thumping is me throwing a tantrum because you put one towel in and called it a load. Balance me, coward.

(109 characters. The line stands alone: no setup, no follow-up.)

## How it works

`main.py` writes the line to `/output/entry.txt` and nothing else. It is
deterministic — the same bytes on every run — and asserts the gate itself
(1–280 UTF-8 characters, not only whitespace) before writing.

## Why this line

Eighteen candidate lines were written, then ranked with gate-then-rank: a
binary-rubric gate on the judge's five criteria (voice only a washing
machine's, surprise of the turn, bite of the attitude, how fast the laugh
lands, freshness), then swapped pairwise comparisons on the 8 survivors.
The thumping tantrum won 12–2. The crowded angles were measured and lost:
the sock-count joke (already in the field), the red sock in the whites
(a known trope), and the 47-minute "quick wash" (meme phrasing).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
