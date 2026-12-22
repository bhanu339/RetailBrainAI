
import csv
from pathlib import Path
from collections import defaultdict

base = Path(__file__).resolve().parent

source = base / "Data" / "Final" / "cleaned_sales_data.csv"
output = base / "Reports" / "final_sales_summary.csv"

summary = defaultdict(float)

with open(source, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        store = row["Store"]
        quantity = int(row["Quantity"])
        price = float(row["Unit_Price"])
        discount = float(row["Discount"])

        sales = quantity * price - discount
        summary[store] += sales

output.parent.mkdir(parents=True, exist_ok=True)

with open(output, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Store", "Total_Sales"])

    for store, total in summary.items():
        writer.writerow([store, round(total, 2)])

print("Final sales summary created!")
print("Store-wise sales:")

for store, total in summary.items():
    print(store, ":", round(total, 2))

print("Grand Total:", round(sum(summary.values()), 2))
