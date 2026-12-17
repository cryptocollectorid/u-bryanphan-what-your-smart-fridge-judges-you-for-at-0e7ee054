import os

ENTRY = "Family, fourth opening at 2 AM and still just staring at the pickle jar \u2014 I'm not a fridge, I'm a cold TV that only shows leftovers."


def validate(entry: str) -> None:
    """Guard the bounty gate: 1-180 UTF-8 characters, exactly one sentence."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} characters; cap is 180")
    # One sentence: a single terminal period, at the very end, and no
    # other sentence-ending punctuation anywhere in the line.
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if any(mark in entry for mark in "!?"):
        raise ValueError("entry must contain no extra sentence punctuation")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
