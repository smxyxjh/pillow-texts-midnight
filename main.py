"""Write the pillow's midnight text to /output/entry.txt."""

from pathlib import Path

LINE = (
    "You drooled, snored, then blamed me for your neck. "
    "I kept the receipts, and they are still damp."
)


def main() -> None:
    if "\n" in LINE:
        raise ValueError("pillow text must be a single line")
    if not 1 <= len(LINE) <= 140 or not LINE.endswith("."):
        raise ValueError(f"pillow text must end with a period within 140 chars: {len(LINE)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
