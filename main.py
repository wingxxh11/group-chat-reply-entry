"""Write the one reply that ends a heated group chat.

The mechanism is exile, not verdict: arguers fight for an audience,
so the reply announces a second, peaceful chat without them and
makes rejoining something they have to apply for at dessert.
127 bytes, 21 words: inside the 25-word brief and the 280-char gate.
"""

import os

LINE = (
    "I've started a second group chat without both of you. "
    "It's been peaceful for 4 minutes. "
    "Rejoining applications open at dessert."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
