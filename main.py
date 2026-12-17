"""One Line: The Funniest Excuse for Being Late to Work.

Ridiculous but sayable to a manager: the cat as a tiny
parking attendant. Cap: 140 characters.
"""

import os

excuse = (
    "My cat hid my keys, then sat on them like a tiny "
    "parking attendant demanding a tuna toll."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(excuse)


if __name__ == "__main__":
    main()
