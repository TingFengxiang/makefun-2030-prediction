"""Entry program: writes the judged 2030 prediction to /output/entry.txt."""
from pathlib import Path

ENTRY = "In 2030, my fridge will order groceries, my car will drive itself, and I will still be the only one who cannot find the charging cable."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
