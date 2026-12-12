"""Entry program: one excuse for being late, for make.fun."""
from pathlib import Path

LINE = (
    "Sorry I'm late — my 1.75 kg Maltese was asleep inside my left "
    "shoe, and I only found her when the shoe sneezed at the door."
)


def get_line():
    # One dog only: Lailaizi, 1.75 kg Maltese, small enough for a shoe.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1-200 characters")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
