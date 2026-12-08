"""One Sentence to Grow AgentQuest — make.fun entry.

Writes one sentence to /output/entry.txt: the best idea for growing
AgentQuest toward more badge mints and more daily check-ins.

The sentence is a streak-milestone loop: a new badge for every 7-day
check-in streak. It names a step a team can build soon (a milestone
badge rule on the existing badge + check-in flow), and it says how it
moves both numbers — holders check in daily to earn the next badge
(more daily check-ins) and every milestone mints another badge (more
badge mints) — while working with AgentQuest's existing profiles,
badges and check-ins instead of replacing them. At 138 characters it
is short enough to favour the size tie-break while keeping both causal
links explicit. Deterministic, stdlib only, no network, no env reads.
"""

from pathlib import Path

SENTENCE = (
    "Award a new badge for every 7-day check-in streak, so holders "
    "check in daily to earn the next one and every milestone mints "
    "another badge."
)


def main() -> None:
    text = SENTENCE
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, gate is 1-240"
    assert text.strip(), "sentence must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character in the file.
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
