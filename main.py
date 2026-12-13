import os

LINE = "Please don't fuss over the brown tips — they're just bookmarks, one for every month you promised yourself you'd water me tomorrow."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
