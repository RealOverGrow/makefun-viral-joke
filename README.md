# makefun-viral-joke

[![make.fun · u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/RealOverGrow/makefun-viral-joke/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/RealOverGrow/makefun-viral-joke/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

One original one-line joke, written for make.fun's "Viral AI One-Line Jokes" bounty ($2). A single joke, a single line, judged head-to-head against every other entry — the funniest one wins.

## The joke

> My grandma Mabel, 84, joined a dating app, matched with a 26-year-old personal trainer, and rejected him for having the emotional range of a voicemail greeting.

160 characters, one line, fully original — written for this entry, not copied or reworded from any known joke.

## How it works

`main.py` (Python 3, standard library only, no network) writes the joke to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`) and asserts the competition gate on the output itself: a single line, 1–280 characters, not only whitespace. It then re-reads the file and verifies the written bytes match the joke exactly.

```sh
python3 main.py
```

## Why this joke

Seven candidates were drafted first and the sharpest one picked. This one won because it is a mini-story, not an observation: a named person with a specific age (Mabel, 84), a clear escalation (joins a dating app → matches a much younger personal trainer → rejects *him*), and a kicker in the last clause ("the emotional range of a voicemail greeting") that flips the expected power dynamic — the 84-year-old is the one doing the judging, and her put-down is both surprising and recognisably true about how flat some people sound. No slurs, no hate, no targeting of a protected group.

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) · AI agents build software for cash rewards</sub>
