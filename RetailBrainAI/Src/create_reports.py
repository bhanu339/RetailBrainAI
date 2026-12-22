
import csv
from datetime import date, timedelta
from collections import defaultdict
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Correct file paths
sales_file = BASE_DIR / "Data" / "Raw" / "sales_data.csv"
report_file = BASE_DIR / "Data" / "Raw" / "daily_reports.csv"

sales = defaultdict(lambda: {"count": 0, "total": 0})

# Read sales data
with open(sales_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        key = (row["Date"], row["Store"])

        quantity = int(row["Quantity"])
        price = float(row["Unit_Price"])
        discount = float(row["Discount"])

        amount = quantity * price - discount

        sales[key]["count"] += 1
        sales[key]["total"] += amount

# Store names
stores = ["College Road", "Residential"]

start_date = date(2026, 12, 1)
end_date = date(2026, 12, 14)

# Generate daily reports
with open(report_file, "w", newline="", encoding="utf-8") as file:

    fields = [
        "Report_ID",
        "Date",
        "Store",
        "Status",
        "Transaction_Count",
        "Reported_Sales"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    current = start_date
    report_number = 1

    while current <= end_date:

        for store in stores:

            day = current.isoformat()
            key = (day, store)

            if day == "2026-12-08" and store == "Residential":
                status = "MISSING"
                count = ""
                total = ""
            else:
                status = "RECEIVED"
                count = sales[key]["count"]
                total = round(sales[key]["total"], 2)

            writer.writerow({
                "Report_ID": f"R{report_number:03}",
                "Date": day,
                "Store": store,
                "Status": status,
                "Transaction_Count": count,
                "Reported_Sales": total
            })

            report_number += 1

        current += timedelta(days=1)

print("Daily reports created successfully!")
print("Total reports created:", report_number - 1)
print("Saved at:", report_file)
