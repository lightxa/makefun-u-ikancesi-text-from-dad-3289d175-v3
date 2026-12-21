"""Write one dad text reply to the entry file."""

from pathlib import Path

ENTRY = (
    "Your mother made a spreadsheet for your future wedding. "
    "You're single. I objected, so now I have a tab."
)


def main() -> None:
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
