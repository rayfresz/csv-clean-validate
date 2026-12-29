# csv-clean-validate

A lightweight, zero-dependency Python utility for cleaning and validating CSV datasets by trimming whitespace, dropping blank rows, and removing duplicate entries.

## Features
- **Zero dependencies:** Built purely with Python's standard library (`csv` and `pathlib`).
- **Whitespace normalization:** Automatically strips leading and trailing spaces from headers and cell values.
- **Deduplication & cleanup:** Removes completely blank rows and exact duplicate records while preserving row order.

## Usage

Run from your terminal on any CSV file:

```bash
python csv_cleaner.py data.csv
```

This outputs `data_cleaned.csv` by default, or you can specify a custom output path:

```bash
python csv_cleaner.py raw_data.csv clean_data.csv
```

## License
Apache-2.0
