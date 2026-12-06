
# Python Excel Data Processor

A Python-based Excel automation tool that cleans spreadsheet data and generates organized Excel output.

## Features

- Reads Excel files (.xlsx).
- Removes completely empty rows.
- Removes duplicate records.
- Cleans extra spaces from text values.
- Exports cleaned data into a separate Excel file.
- Displays a detailed cleaning report.
- Preserves the original Excel file.

## Technologies Used

- Python
- Pandas
- OpenPyXL

## Installation

Install the required libraries:

```bash
python -m pip install pandas openpyxl
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Generate the sample Excel file:

```bash
python create_sample.py
```

4. Run the Excel processor:

```bash
python main.py
```

5. Enter the Excel file path when prompted.

Example:

```text
sample.xlsx
```

## Project Structure

```text
Python-Excel-Data-Processor/
│
├── main.py
├── create_sample.py
├── README.md
└── .gitignore
```

## Sample Cleaning Report

```text
======= EXCEL CLEANING REPORT =======
Original rows       : 6
Empty rows removed  : 1
Duplicates removed  : 1
Final cleaned rows  : 4
Output file         : sample_cleaned.xlsx
=====================================
Excel cleaning completed!
```

## Testing

Tested using sample Excel data containing:

- Duplicate records.
- Completely empty rows.
- Extra spaces in text values.

Verified that the cleaned Excel file is generated successfully without modifying the original file.

## Author

Independent Python Portfolio Project.
