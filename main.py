import pandas as pd
from pathlib import Path


def clean_excel(input_file):
    file_path = Path(input_file)

    if not file_path.exists() or not file_path.is_file():
        print("Error: Excel file not found.")
        return

    try:
        # Read the original Excel file
        df = pd.read_excel(file_path)

        original_rows = len(df)

        # Remove completely empty rows
        df = df.dropna(how="all")
        empty_rows_removed = original_rows - len(df)

        # Clean extra spaces in text cells
        for column in df.select_dtypes(include="object").columns:
            df[column] = df[column].apply(
                lambda value: value.strip() if isinstance(value, str) else value
            )

        # Remove duplicate records
        before_duplicates = len(df)
        df = df.drop_duplicates()
        duplicates_removed = before_duplicates - len(df)

        # Save cleaned data in a new Excel file
        output_file = file_path.with_name(
            file_path.stem + "_cleaned.xlsx"
        )

        df.to_excel(output_file, index=False)

        # Display report
        print("\n======= EXCEL CLEANING REPORT =======")
        print(f"Original rows       : {original_rows}")
        print(f"Empty rows removed  : {empty_rows_removed}")
        print(f"Duplicates removed  : {duplicates_removed}")
        print(f"Final cleaned rows  : {len(df)}")
        print(f"Output file         : {output_file}")
        print("=====================================")
        print("Excel cleaning completed!")

    except PermissionError:
        print("Error: Close the Excel file if it is currently open.")
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    print("===== PYTHON EXCEL DATA PROCESSOR =====")
    input_path = input("Enter Excel file path: ").strip().strip('"')
    clean_excel(input_path)