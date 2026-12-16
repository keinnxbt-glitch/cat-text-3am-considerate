"""Write one 3 A.M. cat text to /output/entry.txt."""

import os

LINE = (
    "wake up. i threw up in your left shoe only, "
    "so technically this is me being considerate"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
