
import csv
from pathlib import Path
from collections import defaultdict

base = Path(__file__).resolve().parent

raw_file = base / "Data" / "Raw" / "sales_data.csv"
clean_file = base / "Data" / "Final" / "cleaned_sales_data.csv"

def calculate_total(filename):
    totals = defaultdict(float)
    count = 0

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            amount = (
                int(row["Quantity"]) * float(row["Unit_Price"])
                - float(row["Discount"])
            )
            totals[row["Store"]] += amount
            count += 1

    return totals, count

raw_totals, raw_count = calculate_total(raw_file)
clean_totals, clean_count = calculate_total(clean_file)

print("RAW TRANSACTIONS:", raw_count)
print("CLEANED TRANSACTIONS:", clean_count)

print("\nINDEPENDENT VERIFICATION:")

for store in raw_totals:
    raw = round(raw_totals[store], 2)
    cleaned = round(clean_totals.get(store, 0), 2)

    print("\nStore:", store)
    print("Raw sales:", raw)
    print("Cleaned sales:", cleaned)

    if raw == cleaned:
        print("Result: VERIFIED")
    else:
        print("Result: MISMATCH")

if raw_count == clean_count and raw_totals == clean_totals:
    print("\nFINAL RESULT: VERIFICATION SUCCESSFUL")
else:
    print("\nFINAL RESULT: VERIFICATION FAILED")
