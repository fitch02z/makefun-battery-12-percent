"""Write the one-line entry for the make.fun battery bounty."""

from pathlib import Path

LINE = "At 12%, I'm a candle with notifications: romantic, brief, and about to ghost you."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
