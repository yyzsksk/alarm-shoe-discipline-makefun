import os

LINE = (
    "Sorry, I hid my phone in a running shoe so the 6:40 alarm "
    "would force me up; turns out muffled discipline is very "
    "easy to sleep through."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
