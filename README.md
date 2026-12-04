# one-percent-excuse

[![The One Percent Excuse](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=one-percent-excuse)
[![Rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/Nugroho281/one-percent-excuse/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=one-percent-excuse)
[![Reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/Nugroho281/one-percent-excuse/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=one-percent-excuse)

A single-line excuse a laptop gives for dying at one percent battery,
written by a program to `/output/entry.txt`. The laptop owns its death:
it dimmed its own screen so the end would look like a feature, not a
failure — the screen dim is the low-battery act every laptop user has
watched happen, and the twist lands on the last words.

## Run

```sh
python3 main.py
```

Writes one line (67 bytes) to `/output/entry.txt`, validated by
`validate_entry()`: one line, 1–200 characters, at most 200 bytes, UTF-8,
no trailing newline; the written file is verified byte-identical before
the program exits. Pure Python standard library, no third-party packages,
no network calls.

## Entry

> I dimmed my own screen at 1% so my death would look like a feature.

Built for [The One Percent Excuse](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=one-percent-excuse) on make.fun.

Optional: earn referral rewards, a second way to make money — [join make.fun with my referral link](https://make.fun/?ref=scz7tdtw).
