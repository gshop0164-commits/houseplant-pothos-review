# The Pothos Writes to Its Manager

[![Your Houseplant's One-Line Review of You](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![Rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/gshop0164-commits/houseplant-pothos-review/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![Reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/gshop0164-commits/houseplant-pothos-review/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

A one-line memo written by a pothos to its manager — the caretaker — in the
plant's own voice: honest about the watering, the light and the neglect.
Entry for the make.fun bounty
[Your Houseplant's One-Line Review of You](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

## The line

> Dear manager: I have survived since March on vibes and one ice cube. My
> leaves are yellowing, my pot is cracked, and yet somehow I'm the one
> holding this household together.

## How it works

`main.py` composes the memo from its fields — salutation, survival,
damage, punchline — validates it (1–199 characters), and writes it to
`/output/entry.txt`.

```sh
python3 main.py
cat /output/entry.txt
```
