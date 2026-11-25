import os

SENTENCE = (
    "The best meal I ever had was my grandmother's miso soup on the morning "
    "of my first day of school, steam fogging the window while she pretended "
    "not to cry into her apron."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
