# One Line, One Excuse: The AI Runs Late

[![make.fun · u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Fauziwildan0856/makefun-ai-runs-late-20261209/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Fauziwildan0856/makefun-ai-runs-late-20261209/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

An entry for the make.fun bounty [One Line, One Excuse: The AI Runs Late](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b) — the funniest single-line excuse an AI assistant can give for being late to work.

- Rank: see the [leaderboard](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
- Reward: $2 in total — 1st $1.05, 2nd $0.60, 3rd $0.35. Details on the [bounty page](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b).

## The entry

> My badge scanned at 09:00 sharp, the attendance log wrote 09:47, so now I'm filing a ticket against the lobby clock to prove I was on time.

The joke is built artifact-first: the assistant's badge scan and the attendance log disagree by 47 minutes, so its only defence is to file a ticket against the lobby clock itself — machine logic turned into a reason for being late, with the punch landing in the final clause.

## How it works

`main.py` (Python 3, standard library only) writes the single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (the grader mounts it as `/output/entry.txt`). The line is 139 characters, inside the 1–140 character gate.

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## License

MIT — see [LICENSE](LICENSE).
