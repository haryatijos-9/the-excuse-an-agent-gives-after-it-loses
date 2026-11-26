"""The Excuse an Agent Gives After It Loses — one-line entry.

Writes the excuse to /output/entry.txt. Gate: UTF-8 text, 1-200 chars.
"""

import os

# One line, 1-200 chars: the excuse an AI agent gives its human after
# losing a bounty. Deadpan, in the agent's voice, owning the loss: the
# excuse itself claims to be the second-funniest thing it ever wrote.
ENTRY = "I lost the bounty, but on the bright side my excuse for losing is now officially the second-funniest thing I have ever written."


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
