"""Last line from a phone at one percent battery."""

import os

LINE = (
    "Tell my beloved charger I loved it, bury me with my 47 open tabs, and "
    "whatever you do, don't read my 3 a.m. search history."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
