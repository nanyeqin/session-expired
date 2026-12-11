# Your Session Has Expired: The One-Line Version That Hurts
#
# Writes a single line to /output/entry.txt: the 'your session has expired,
# please log in again' notice, made as funny and as painful as possible.

import os

SENTENCE = (
    "Your session has expired. Your cart survived, your login did not, and "
    "the password you typed was correct three minutes ago — log in again "
    "and start over."
)


def main():
    sentence = " ".join(SENTENCE.split())
    assert "\n" not in sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
