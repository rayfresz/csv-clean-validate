import csv
import sys
from pathlib import Path

def clean_csv(input_path: Path, output_path: Path):
    if not input_path.exists():
        print(f"Error: {input_path} not found.")
        sys.exit(1)

    cleaned_rows = []
    seen = set()
    removed_empty = 0
    removed_dupes = 0

    with input_path.open(mode="r", encoding="utf-8", newline="") as infile:
        reader = csv.reader(infile)
        header = next(reader, None)
        if header is None:
            print("Error: CSV file is empty.")
            sys.exit(1)

        cleaned_header = [col.strip() for col in header]
        cleaned_rows.append(cleaned_header)

        for row in reader:
            stripped_row = [cell.strip() for cell in row]
            if not any(stripped_row):
                removed_empty += 1
                continue
            row_tuple = tuple(stripped_row)
            if row_tuple in seen:
                removed_dupes += 1
                continue
            seen.add(row_tuple)
            cleaned_rows.append(stripped_row)

    with output_path.open(mode="w", encoding="utf-8", newline="") as outfile:
        writer = csv.writer(outfile)
        writer.writerows(cleaned_rows)

    print(f"✅ Cleaned '{input_path.name}' -> '{output_path.name}'")
    print(f"   Removed {removed_empty} empty row(s) and {removed_dupes} duplicate row(s).")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python csv_cleaner.py <input.csv> [output.csv]")
        sys.exit(1)
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_name(f"{src.stem}_cleaned.csv")
    clean_csv(src, dst)
