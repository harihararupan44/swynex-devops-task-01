
import csv
import os
import sys

INPUT_FILE = "input/practice-data.csv"
OUTPUT_FILE = "output/validated-data.csv"

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]


def validate_data(input_file=INPUT_FILE):
    if not os.path.exists(input_file):
        print("ERROR: Input file not found")
        return False

    with open(input_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            print("ERROR: Input file is empty")
            return False

        if reader.fieldnames != REQUIRED_FIELDS:
            print("ERROR: Invalid CSV columns")
            return False

        rows = list(reader)

    if not rows:
        print("ERROR: Input file is empty")
        return False

    for line_number, row in enumerate(rows, start=2):
        if any(not (value or "").strip() for value in row.values()):
            print(f"ERROR: Missing value at line {line_number}")
            return False

        try:
            duration = int(row["duration_seconds"])
        except ValueError:
            print(f"ERROR: Invalid duration at line {line_number}")
            return False

        if duration < 0:
            print(f"ERROR: Negative duration at line {line_number}")
            return False

    os.makedirs("output", exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=REQUIRED_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    print("SUCCESS: Data validation completed")
    print("Total records:", len(rows))
    print("Output:", OUTPUT_FILE)
    return True


if __name__ == "__main__":
    input_path = sys.argv[1] if len(sys.argv) > 1 else INPUT_FILE
    success = validate_data(input_path)
    sys.exit(0 if success else 1)
