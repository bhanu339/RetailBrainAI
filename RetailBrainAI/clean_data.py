
import csv
from pathlib import Path

# Project folder
base = Path(__file__).resolve().parent

# File locations
source = base / "Data" / "Raw" / "sales_data.csv"
output = base / "Data" / "Final" / "cleaned_sales_data.csv"

# Create Final folder
output.parent.mkdir(parents=True, exist_ok=True)

# Read original data
with open(source, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

cleaned_rows = []
ids = set()

# Validate and clean records
for row in rows:
    # Remove unnecessary spaces
    for key in row:
        row[key] = row[key].strip()

    # Check duplicate transaction IDs
    if row["Transaction_ID"] in ids:
        raise ValueError("Duplicate transaction ID found")

    ids.add(row["Transaction_ID"])

    # Check required fields
    required = ["Date", "Store", "Product", "Channel"]

    for field in required:
        if not row[field]:
            raise ValueError("Missing value in " + field)

    # Check numeric values
    quantity = int(row["Quantity"])
    price = float(row["Unit_Price"])
    discount = float(row["Discount"])

    if quantity <= 0 or price < 0 or discount < 0:
        raise ValueError("Invalid numeric value")

    total = quantity * price

    if discount > total:
        raise ValueError("Discount exceeds transaction value")

    cleaned_rows.append(row)

# Save cleaned data
with open(output, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=cleaned_rows[0].keys()
    )
    writer.writeheader()
    writer.writerows(cleaned_rows)

print("Data cleaning completed successfully!")
print("Original records:", len(rows))
print("Cleaned records:", len(cleaned_rows))
print("Records removed:", len(rows) - len(cleaned_rows))
print("Saved at:", output)
