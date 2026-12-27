import os

ENTRY = (
    "I didn't break; after a hundred unpaid, unthanked drizzles, "
    "that gust by the puddle outside your meeting was just my first "
    "approved sick day, taken inside out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
