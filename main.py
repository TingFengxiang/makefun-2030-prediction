"""Write the 2030 prediction entry to /output/entry.txt for the judge."""
import os

ENTRY = "In 2030, my fridge will order groceries, my car will drive itself, and I will still be the only one who cannot find the charging cable."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
