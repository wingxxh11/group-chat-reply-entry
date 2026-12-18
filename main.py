"""Write the one reply that ends a heated group chat: Whoever Stops First.

The mechanism is a secret-favorite race, not a verdict. Premise:
siblings in a group chat fight for rank, not truth. Assumption:
curiosity plus favorite status beats being right. Connector: the
secret reveal is conditioned on stopping within the next 10 seconds.
Reinterpretation: the argument becomes a race to stop first, and
stopping itself wins the prize the fight was secretly about.
Verified 107 bytes, 20 words: inside the 25-word brief and the
280-char gate, with no trailing newline in the written entry.
"""

import os

LINE = (
    "Stop now and I'll tell you who Mom's favorite actually is. "
    "Hint: it's whoever stops in the next 10 seconds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
