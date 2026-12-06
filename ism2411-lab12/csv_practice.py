"""
REFLECTION

1. Why csv.DictReader is easier to read than csv.reader:
'csv.DictReader' is way easier to read and maintain because you access columns by their actual header names, like 'row["product"] and 'row["price"]', instead of guessing what 'row[0]' or 'row[1]' stands for. If someone adds a new column to the CSV later or swaps two columns around, index numbers like 'row[1]' will break or pull the wrong numbers, whereas 'DictReader' still grabs the exact right column by name. 

2. Using CSV scripts in medical sales:
Since I want to go into medical sales, I could use a Python CSV script like this to take raw hospital order exports and automatically summarize total units sold and revenue per medical device or territory. Instead of manualy sorting huge spreadsheets every week, the script can clean the data and export a ready-to-share summary CSV for my manager or hospital accounts in seconds.
"""
import csv

# Exercise 2: Read and print raw rows
with open("data/sales.csv", mode="r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Exercise 3: Skip the header and compute line totals 
print("\n---Exercise 3---")
with open("data/sales.csv", mode="r", newline="") as file:
    reader = csv.reader(file)
    next(reader) # skip header row
    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])
        line_total = price * quantity
        print(f"{product}: {quantity} x ${price:.2f} = ${line_total:.2f}")

# Exercise 4: Rewrite with DictReader and grand total
print("\n--- Exercise 4 ---")
grand_total = 0.0
with open("data/sales.csv", mode="r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        line_total = price * quantity 
        grand_total += line_total
        print(f"{product}: {quantity} x ${price:.2f} = ${line_total:.2f}")

print(f"Grand Total: ${grand_total:.2f}")

# Exercise 5: Group by product
print("\n--- Exercise 5 ---")
product_summary = {}
with open("data/sales.csv", mode="r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        line_total = price * quantity

        if product not in product_summary:
            product_summary[product] = {"units": 0, "revenue": 0.0}

        product_summary[product]["units"] += quantity
        product_summary[product]["revenue"] += line_total

for product in sorted(product_summary):
    units = product_summary[product]["units"]
    revenue = product_summary[product]["revenue"]
    print(f"{product}: {units} units, ${revenue:.2f}")

# Exercise 6: Write a cleaned summary CSV
print("\n--- Exercise 6 ---")
with open("data/product_summary.csv", mode="w", newline="") as file:
    fieldnames = ["product", "units_sold", "revenue"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    for product in sorted(product_summary):
        writer.writerow({
            "product": product,
            "units_sold": product_summary[product]["units"],
            "revenue": round(product_summary[product]["revenue"], 2)
        })

with open("data/product_summary.csv", mode="r") as file:
    print(file.read())

# Exercise 7: Handle a missing file
print("--- Exercise 7 ---")
try:
    with open("data/does_not_exist.csv", mode="r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found: data/does_not_exist.csv does not exist.")