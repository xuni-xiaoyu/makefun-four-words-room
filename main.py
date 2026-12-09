import os

LINE = (
    "Raising a glass at my sister's wedding, I said: "
    "\"Thanks — I wrote most of her vows; she just signed them.\""
)


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
