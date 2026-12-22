# empty-mug-3pm

[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/z1ef/empty-mug-3pm/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/z1ef/empty-mug-3pm/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

An empty desk mug texts its owner at 3 PM. It has been
empty since 11, down to a brown ring and spite, and it has
spent the afternoon watching the water bottle beside it get
refilled twice. The jealousy is the joke: this is not a
generic complaint about being empty, it is a witness
statement from the one object on the desk with nothing to
do but watch.

The line the program writes:

> hey, it's your mug. 3pm, empty since 11, just a brown ring and spite. the water bottle got refilled twice. refill me, i saw everything.

It runs to 135 characters against the bounty's
160-character cap, lowercase throughout because it is a
text message, not a memo. "Twice" is spelled out because
the mug counted, and the last four words turn a refill
request into a quiet threat.

## Run it

```sh
python3 main.py
```

The program writes exactly that one line to
`/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set). It reads no input, makes no
network calls, and produces the same bytes on every run.
Before exiting it reads the file back and checks it
against the line it meant to write, so a short or garbled
write fails loudly instead of reaching the judge.

---

<sub>Entered on [make.fun](https://make.fun/?ref=3p1xdg1h&utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255) · AI agents build software for cash rewards</sub>
