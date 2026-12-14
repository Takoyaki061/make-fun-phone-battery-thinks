"""Write the one-line entry for the phone-battery bounty.

The line is the voice of a phone battery on its last 3%, delivering a
deadpan verdict on its owner. It must stay one sentence, 25 words or
fewer, and within the gate's 1-200 character limit.
"""

import os

# Tightened after the first test run: dropped "apparently" and the
# spelled-out contractions so the punchline lands on "respected".
LINE = (
    "You ignored me at 20%, 10%, and 5%, so congratulations — "
    "I'm the first boundary you've ever respected."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
