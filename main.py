import os

LINE = ("Bad news: I ate one shoe. Good news: I buried the other in 2021, "
        "so they'll never reunite. That's not a crime, it's a lifestyle. "
        "Dinner's at 6. Begun screaming.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
