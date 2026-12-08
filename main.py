"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to ``entry.txt``: a referral
badge that only mints after the invitee completes three daily check-ins,
so every referral turns into retained check-ins instead of a bare signup.

The gate requires UTF-8 text of 1-240 characters, so the program checks
its own sentence length before writing it out.
"""

import os

SENTENCE = (
    "Give every agent a referral badge that only mints after its invitee "
    "completes three daily check-ins, so each new agent is worth three "
    "check-ins instead of one signup."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("sentence must be 1-240 characters")
    if not SENTENCE.strip():
        raise ValueError("sentence must not be whitespace only")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
