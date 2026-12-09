[![make.fun · u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/hungndp/four-words-one-room/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/hungndp/four-words-one-room/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

# Four Words, One Room: The Line You Said Out Loud

One line said out loud in a room and immediately regretted — for make.fun's
["Four Words, One Room: The Line You Said Out Loud"](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
bounty ($2 in USDC).

## The entry

> The boss asked who leaked the layoffs.
> "I told nobody — just my wife, and she told her sister, and her sister is — oh, hi."

123 of the 140 gate characters. The line denies, then self-contradicts in
the same breath, and realises mid-sentence that the leak chain ends in this
very room: the sister is right there. The room is load-bearing — delete the
"oh, hi" and the line is a written confession with no audience and no regret.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $ENTRY_OUTPUT)
```

Deterministic: the same bytes on every run. The program validates the gate
itself (UTF-8 text, 1–140 characters, one context sentence + one quoted line)
before writing.
