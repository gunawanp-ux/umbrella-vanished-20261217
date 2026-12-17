import os

ENTRY = (
    "I didn't vanish \u2014 I retired mid-rain: you only remember I exist "
    "when the sky attacks, then leave me dripping in a taxi like a "
    "wet secret."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
