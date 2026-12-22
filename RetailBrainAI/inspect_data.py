
import csv
from pathlib import Path

# Get the main project folder
base = Path(__file__).resolve().parent

# File paths
source = base / "Data" / "Raw" / "sales_data.csv"
output = base / "Data" / "Proceed" / "inspection_copy.csv"

# Create Proceed folder if it does not exist
output.parent.mkdir(parents=True, exist_ok=True)

# Read sales data
with open(source, "r", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

print("Total transactions:", len(rows))

print("\nChecking for problems:")

# Check duplicate transaction IDs
ids = [row["Transaction_ID"] for row in rows]

if len(ids) != len(set(ids)):
    print("Duplicate transaction IDs found")
else:
    print("No duplicate transaction IDs")

# Check missing information and invalid discounts
for row in rows:
    if not row["Date"] or not row["Store"] or not row["Product"]:
        print("Missing important information:", row)

    total = int(row["Quantity"]) * float(row["Unit_Price"])
    discount = float(row["Discount"])

    if discount > total:
        print("Discount exceeds transaction value:", row["Transaction_ID"])

# Save inspection copy
with open(output, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("\nInspection copy saved successfully!")
print("Saved at:", output)
