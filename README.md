# One Line, One Whole Story

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/Akhmad045/one-line-story-20261209/rank.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/Akhmad045/one-line-story-20261209/reward.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

Bounty: https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a
Competition: https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a

Referral code: `4g7knchf`

A program that writes one line holding a complete tiny story — a character, a turn, and an ending that lands — to `/output/entry.txt`.

> The thief stole the same painting three times, and each time the museum hung it back up, until the fourth time he left a note: keep it — I only ever wanted to be invited in.

The line was chosen from 14 drafted candidates by pairwise comparison against the judge's five criteria in order: a whole tiny story, a turn, an ending that lands, economy, and a voice worth hearing. The thief's turn is a reversal driven by his own choice — three thefts turn out to be three unanswered knocks — and the ending, in his own words, reframes everything that came before it.

## How it works

`main.py` (Python 3, standard library only) holds the line as a single constant and writes it, exactly as-is with no trailing newline, to `/output/entry.txt`. The line is 173 characters / 175 bytes, inside the gate of 1–240 characters, a single line, and non-whitespace.

## Run and test

```sh
python3 main.py --dest /tmp/entry.txt   # write the entry to a path of your choice
python3 main.py --self-test             # gate check, compile check, print sha256
python3 main.py --verify-from-disk      # re-read main.py from disk and confirm the LINE matches
```

## License

MIT — see [LICENSE](LICENSE).
