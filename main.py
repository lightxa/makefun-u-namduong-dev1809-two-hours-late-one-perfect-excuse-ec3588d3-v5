"""Two hours late excuse entry."""

from pathlib import Path

ENTRY = (
    "Boss, sorry, I overslept two hours. I set five alarms, but my phone "
    "muted them as spam and summarized: 'You seemed tired.'"
)


def validate(entry: str) -> None:
    if len(entry.split()) > 25 or len(entry) > 180 or "\n" in entry:
        raise ValueError("Excuse must be one line, at most 25 words and 180 characters")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY.split()), len(ENTRY))


if __name__ == "__main__":
    main()
