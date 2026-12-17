"""Pillow text entry."""

import os

LINE = "You drooled, snored, then blamed me for your neck. I kept the receipts, and they are still damp."


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip() or len(text) > 140:
        raise ValueError("entry must be non-empty and at most 140 characters")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
