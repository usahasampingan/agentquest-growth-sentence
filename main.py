"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence) to /output/entry.txt.
Deterministic: no network, no file reads, no randomness, no clock.
"""

import os

SENTENCE = (
    "Give each minted core badge one banked streak shield that saves a "
    "holder's check-in streak the first time they miss a day, so one "
    "slip no longer wipes weeks of progress and holders keep checking "
    "in daily instead of quitting after a reset."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
