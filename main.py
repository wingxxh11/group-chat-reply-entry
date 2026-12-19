"""Write the one reply that ends a heated group chat: Data Like Animals.

The mechanism is a Wi-Fi password hostage, not a verdict. Premise:
the group fights over pride while sharing one router. Assumption:
connectivity beats being right. Connector: the first apology, with
no spaces, is literally the new password, on a 10-second clock.
Reinterpretation: a benign violation (the password is held hostage)
obeying a named alternative norm (an apology unlocks it), so the
argument becomes a race to apologize first. Verified 118 bytes,
22 words: inside the 25-word brief and the 280-char gate, with no
trailing newline in the written entry.
"""

import os

LINE = (
    "I changed the Wi-Fi password to the first apology, no spaces. "
    "You have 10 seconds before we all use data like animals."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
