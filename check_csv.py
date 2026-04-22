"""
check_csv.py — Quick utility to inspect CSV file headers and sample rows.
Run this BEFORE text_report.py to verify your data files are correct.

Usage:
    python check_csv.py
"""


def check_file(file_path, delimiter, label):
    """
    Print the headers and first 2 rows of a CSV file.

    Parameters:
        file_path (str): Path to the CSV file.
        delimiter (str): The delimiter character.
        label (str): A label for display purposes.
    """
    print(f"--- {label} ({file_path}) ---")
    print(f"  Delimiter: '{delimiter}'")
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            first_line = f.readline().strip()
            headers = first_line.split(delimiter)
            print(f"  Columns found: {len(headers)}")
            for i, h in enumerate(headers):
                print(f"    [{i}] '{h.strip()}'")
            print()
            print("  First 2 data rows:")
            for row_num in range(2):
                line = f.readline().strip()
                if line:
                    # Show first 120 chars
                    display = line[:120]
                    if len(line) > 120:
                        display += "..."
                    print(f"    Row {row_num + 1}: {display}")
                else:
                    print(f"    Row {row_num + 1}: (empty)")
        print()
    except FileNotFoundError:
        print(f"  ERROR: File '{file_path}' not found!")
        print(f"  Make sure it is in the same folder as this script.")
        print()


def main():
    """Check both CSV files with semicolon delimiter."""
    print("=" * 60)
    print("  CSV Format Checker for Parks & Food Assets")
    print("=" * 60)
    print()

    # Parks CSV
    check_file("parks.csv", ";", "Parks Dataset")

    # Food assets CSV
    check_file("community-gardens-and-food-trees.csv", ";",
               "Food Assets Dataset")

    print("=" * 60)
    print("WHAT TO CHECK:")
    print()
    print("Parks CSV should have columns like:")
    print("  ParkID, Name, Hectare, NeighbourhoodName, Facilities,")
    print("  Washrooms, geo_point_2d")
    print()
    print("Food Assets CSV should have columns like:")
    print("  MAPID, NAME, ADDRESS, YEAR, NUMBER_OF_PLOTS,")
    print("  FOOD_TREE_COUNT, NEIGHBOURHOOD, geo_point_2d")
    print()
    print("If columns look wrong (e.g., only 1 giant column),")
    print("the delimiter might be comma instead of semicolon.")
    print("Let Claude know and I will fix the code.")
    print("=" * 60)


if __name__ == "__main__":
    main()
