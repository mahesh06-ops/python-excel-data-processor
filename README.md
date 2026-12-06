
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

## How to Run

1. Install Python.
2. Install dependencies:

   ```bash
   python -m pip install pandas openpyxl
   ```

3. Generate the sample Excel file:

   ```bash
   python create_sample.py
   ```

4. Run the processor:

   ```bash
   python main.py
   ```

5. Enter the Excel file path when prompted.

## Project Files
- `main.py` – Excel cleaning program.
- `create_sample.py` – Generates sample Excel data.
- `sample.xlsx` – Original sample data.
- `sample_cleaned.xlsx` – Cleaned output.

## Testing
Tested using sample Excel data containing duplicate records, an empty row, and extra spaces.

## Author
Independent Python portfolio project.
