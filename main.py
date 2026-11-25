import os

SENTENCE = (
    "The best meal I ever had was my grandmother's miso soup on my first "
    "morning of school, a little too salty that day, because her tears kept "
    "slipping in while she pretended to watch the steam."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
