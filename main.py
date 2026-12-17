"""Write the pillow's midnight text to /output/entry.txt."""

import os

LINE = (
    "We need to talk: you drooled, flipped me twice, and still chose the "
    "phone; I am the one who holds your head together."
)

# The pillow's case, item by item:
# - Drool is exhibit one, because it is personal and undeniable.
# - Flipped twice shows the restlessness was noticed and counted.
# - The phone is the rival, chosen at midnight over sleep itself.
# - The close turns complaint into loyalty: it holds your head together.
# Ending on a period gives the text its deadpan finality.


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
