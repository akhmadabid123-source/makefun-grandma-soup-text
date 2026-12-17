# Grandma's one-line text, under the 120-character gate.
import os

ENTRY = (
    "I made soup, sweetie. Your freezer has 9 tubs labeled 'soup?' — "
    "I forgot which is which. One is gravy. Love, Grandma"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
