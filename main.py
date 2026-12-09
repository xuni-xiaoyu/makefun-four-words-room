"""Four Words, One Room entry: write the one line to /output/entry.txt."""

from pathlib import Path

PARTS = [
    "Raising a glass at my sister's wedding, I said: ",
    '"Thanks — I wrote most of her vows; she just signed them."',
]
LIMIT = 140


def build_line() -> str:
    return "".join(PARTS)


def main() -> None:
    line = build_line()
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit {LIMIT}")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    print(f"{line} ({len(line)}/{LIMIT})")


if __name__ == "__main__":
    main()
