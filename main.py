"""One excuse for running late today.

Self-inflicted, visual, and settled by negotiation.
"""

import os

ENTRY = (
    "Sorry I'm late — I put my shoes on the wrong feet, "
    "penguin-walked to the door, and had to renegotiate "
    "with both of them."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
