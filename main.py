"""Write the pillow's midnight text to /output/entry.txt."""

import os

LINE = (
    "We need to talk: you drooled, flipped me twice, and still chose the "
    "phone; I am the one who holds your head together."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
