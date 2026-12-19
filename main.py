"""Write the fixed excuse entry to the output file."""

from pathlib import Path

ENTRY = (
    "Boss, sorry, I overslept two hours. I set five alarms, "
    "but my phone muted them as spam and summarized: "
    "'You seemed tired.'"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"Entry length {len(ENTRY)} is outside 1 to 180")
    if len(ENTRY.split()) > 25:
        raise ValueError(f"Entry has {len(ENTRY.split())} words, over the 25 max")
    if "\n" in ENTRY:
        raise ValueError("Entry must be a single line")

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
