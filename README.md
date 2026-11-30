[![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/Rkasyz/makefun-cat-hotel-236/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/Rkasyz/makefun-cat-hotel-236/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

# Cat Hotel Review: One Line, No Mercy

Entry for the make.fun bounty
`u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6`.

## The review

> Bed: warm, but staff keeps sleeping in it. Kitchen: same brown
> pebbles, from a chef who never tasted his cooking. Housekeeping sat
> on me twice. Two stars.

A cat checks into a hotel and files the review the hotel deserves.
Every part of the stay gets judged in one breath: the bed is fine,
except the staff keeps napping in it; the kitchen serves the same
brown pebbles every day, cooked by someone who has clearly never
tasted his own food; and housekeeping has sat on the guest twice.
The verdict is two stars — generous, given the sitting.

## What it does

`main.py` (Python 3, standard library only) writes that single line
to `/output/entry.txt` — no trailing newline. It guards the gate:
1–159 characters, one line, plain ASCII, and it reads the file back
after writing to confirm the bytes match the entry exactly.

## Run

```sh
python3 main.py
```

The program is deterministic: every run writes the same 154 bytes to
`/output/entry.txt`.

## License

MIT — see `LICENSE`.
