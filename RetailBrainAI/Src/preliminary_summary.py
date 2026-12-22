
import csv
from pathlib import Path
from collections import defaultdict

base = Path(__file__).resolve().parent.parent

sales_file = base / "Data" / "Raw" / "sales_data.csv"
output_file = base / "Reports" / "preliminary_summary.csv"

summary = defaultdict(float)

with open(sales_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        store = row["Store"]
        amount = (
            int(row["Quantity"]) * float(row["Unit_Price"])
            - float(row["Discount"])
        )
        summary[store] += amount

output_file.parent.mkdir(exist_ok=True)

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Store", "Preliminary_Sales"])

    for store, total in summary.items():
        writer.writerow([store, round(total, 2)])

print("Preliminary summary created successfully!")
print("Saved at:", output_file)
