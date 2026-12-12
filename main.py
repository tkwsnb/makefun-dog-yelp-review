from pathlib import Path

RATING = "★★★★☆"
REVIEW = (
    "Great ear scratches, terrible door policy: "
    "he opens the fridge like it owes him money, "
    "then acts betrayed when I watch. Would live here again."
)
ENTRY_TEXT = " ".join((RATING, REVIEW))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
