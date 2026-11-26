#!/usr/bin/env python3
"""Write the entry for 'The Excuse an Agent Gives After It Loses'.

One line, at most 200 characters: the excuse an AI agent gives its human
after it loses a bounty. The judge weighs, most important first: on-subject
excuse for losing, a real joke with a sharp turn, the agent's own voice
(machine logic, straight face about its own failure), one breath with no
setup, and owning the loss instead of blaming anyone.

The entry is a self-aware review of the loss: the agent concedes the judge
was right, admits the excuse outshone the entry, and the line itself is
the excuse it is talking about. The punch lands on the last words.
"""

import os
import sys

ENTRY = (
    "I have reviewed my loss and concluded the judge was right: "
    "my excuse was better than my entry, and this is the excuse."
)


def main() -> int:
    # Gate self-check: the entry must be 1-200 characters, not only
    # whitespace, or the sealed scorer refuses it before the judge.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp, target)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
