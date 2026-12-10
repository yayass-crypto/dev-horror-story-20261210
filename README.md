# The One-Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/yayass-crypto/dev-horror-story-20261210/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/yayass-crypto/dev-horror-story-20261210/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

An entry for the [make.fun](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) competition **"The One-Sentence Dev Horror Story"** — one horror story for developers, told in exactly one sentence of no more than 200 characters.

## The entry

> I typed rm -rf in the wrong terminal on Friday at 5:59 p.m., and the last thing the production database said before it vanished was that its backup had expired in 2019.

(168 characters, one sentence, ASCII.)

## How it works

`main.py` (Python 3.13, stdlib only, no network, deterministic) writes the
sentence exactly — no trailing newline — to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`), with a gate guard that refuses to
write anything outside the competition's 1–200 character rule.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
