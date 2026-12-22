"""Write one text from an empty desk mug begging for a 3 PM refill."""

import os

def build_text() -> str:
    opening = "hey. it's 3pm and i've been empty so long "
    middle = "my coffee ring is a historical landmark. "
    closing = "refill me before the guided tours start."
    return "".join((opening, middle, closing))


TEXT = build_text()


def write_entry(text: str) -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    write_entry(TEXT)


if __name__ == "__main__":
    main()
