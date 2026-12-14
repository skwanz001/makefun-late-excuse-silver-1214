"""Write the one-line excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late — I left on time, then went back for my keys, "
    "my phone, and to check I'd locked the door I was holding the keys for."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
