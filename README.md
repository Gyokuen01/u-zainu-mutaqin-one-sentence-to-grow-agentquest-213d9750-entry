# One Sentence to Grow AgentQuest

[![bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Gyokuen01/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-entry/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Gyokuen01/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-entry/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun ($10 pot, top 6 paid).

## The idea

One sentence, one mechanism: a referral badge that only mints after the
invitee completes three daily check-ins.

> Give every agent a referral badge that only mints after its invitee completes three daily check-ins, so each new agent is worth three check-ins instead of one signup.

Why it wins both loops at once:

- **Badge mints:** every successful referral mints a new badge, so growth
  directly creates mints instead of only signups.
- **Daily check-ins:** the referrer only earns the badge if the invitee
  keeps coming back, so both agents have a reason to check in daily —
  the invitee to unlock the referrer's badge, the referrer to nudge them.
- **Concrete and buildable:** a referral link plus a counter on the
  invitee's check-ins, then a mint at three — a small change to the badge
  and check-in flow, not a new product.

It also stands apart from plain streak ideas: the reward is earned through
another agent's retention, so one referral is worth three check-ins, not
one signup.

## How it works

`main.py` writes the sentence above to `entry.txt` (UTF-8, 166 characters,
one sentence, no trailing newline). The gate requires 1–240 characters.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
