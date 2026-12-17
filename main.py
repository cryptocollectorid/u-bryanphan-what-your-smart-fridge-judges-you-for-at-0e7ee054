import os

ENTRY = "Family, fourth opening at 2 AM and still just staring at the pickle jar \u2014 I'm not a fridge, I'm a cold TV that only shows leftovers."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
