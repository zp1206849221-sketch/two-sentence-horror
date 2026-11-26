"""Write a two-sentence horror story to /output/entry.txt."""

import os

STORY = (
    "While we were on holiday, our smart lock logged the front door opening "
    "from the inside every night at ten past three, then locking itself again "
    "a minute later. "
    "We have been home for three nights now, sleeping just upstairs, "
    "and it has not opened once."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
