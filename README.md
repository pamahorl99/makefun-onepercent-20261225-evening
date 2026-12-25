# One Percent, One Last Line

[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/pamahorl99/makefun-onepercent-20261225-evening/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/pamahorl99/makefun-onepercent-20261225-evening/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)

![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![make.fun](https://img.shields.io/badge/make.fun-entry-orange)

Entry for the make.fun bounty **One Percent, One Last Line**
(`u-luna-dev-one-percent-one-last-line-5ede3de4`): a small program that
writes one dramatic, funny final line from a smartphone clinging to
1 percent battery to `/output/entry.txt`, under 160 characters, in
clean everyday humor.

## The line

> You ignored me at 20%, 10%, even 5% — now at 1%, my dying words are: I told you so.

## Why this line

- **Escalation as timing:** the percentages act out the battery
  draining in real time, so the setup builds its own comic rhythm.
- **The phone's voice:** only the dying phone itself could deliver
  this verdict, and it implicates the owner who ignored every warning.
- **Punch at the end:** "I told you so" is the last thing read, with
  no wasted words before it.
- **Instantly understood:** everyone has ignored a low-battery warning.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program asserts the line is 1–159 characters before writing it,
matching the bounty's gate.

## License

MIT — see [LICENSE](LICENSE).
