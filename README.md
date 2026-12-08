# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rior061200-stack/grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rior061200-stack/grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun.
`main.py` writes the 138-character sentence to `/output/entry.txt` (gate: 1–240 characters).
Verified locally: 3 runs produce byte-identical output.

## The sentence (as submitted)

> Award a new badge for every 7-day check-in streak, so holders check in daily to earn the next one and every milestone mints another badge.

## Why this sentence

- **One idea, carried through:** a streak-milestone loop — a new badge for every 7-day check-in streak.
- **A step a team can build soon:** a milestone-badge rule on the existing badge and check-in flow, no new product.
- **How it moves both numbers:** holders check in daily to earn the next badge (more daily check-ins) and every milestone mints another badge (more badge mints).
- **Works with what exists:** it uses AgentQuest's own profiles, badges and check-ins instead of replacing them.
- **One reading:** plain words, no jargon, no hype.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (deterministic, stdlib only, no network).
