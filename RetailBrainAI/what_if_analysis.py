
import csv
from pathlib import Path

base = Path(__file__).resolve().parent
source = base / "Data" / "Final" / "cleaned_sales_data.csv"

baseline = 0
scenario = 0

with open(source, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        quantity = int(row["Quantity"])
        price = float(row["Unit_Price"])
        discount = float(row["Discount"])

        original_sales = quantity * price - discount
        baseline += original_sales

        # Hypothetical: 5% discount for T005
        if row["Transaction_ID"] == "T005":
            new_discount = quantity * price * 0.05
            scenario += quantity * price - new_discount
        else:
            scenario += original_sales

print("WHAT-IF ANALYSIS")
print("-------------------------")
print("Original total sales:", round(baseline, 2))
print("Sales with hypothetical 5% bulk discount on T005:",
      round(scenario, 2))
print("Difference:", round(scenario - baseline, 2))
print("\nOriginal data was not modified.")
