# REFLECTION 1:
# Python and Excel can both organize data, calculate totals, and filter information. Python is better for automating large datasets and repeating tasks, while Excel makes it easier to visually explore data and create charts without programming.

# REFLECTION 2:
#A business could use an append-mode log to record each time an order is processed. Append mode is useful because it saves each new entry without deleting previous records.

# EXERCISE 1: Get the file

import csv
from datetime import datetime

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    rows = list(reader)

print("CSV file successfully opened!")
print("Header:", rows[0])
print("Number of data rows:", len(rows) - 1)

# EXERCISE 2: Read and print raw rows

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)


        # EXERCISE 3: Skip the header

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)

    print("Header:", header)

    for row in reader:
        print(row)

        # EXERCISE 4: Compute totals

total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    next(reader)

    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        total = price * quantity

        total_revenue += total

        print(
            f"{product}: {quantity} units "
            f"× ${price:.2f} = ${total:.2f}"
        )

print(f"Total revenue: ${total_revenue:.2f}")

# EXERCISE 5: Filter and write

original_count = 0
written_count = 0

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    next(reader)

    with open("data/cleaned.csv", "w", newline="") as output:
        writer = csv.writer(output)

        writer.writerow(["Product", "Price", "Qty", "Total"])

        for row in reader:
            original_count += 1

            product = row[0]
            price = float(row[1])
            quantity = int(row[2])

            total = price * quantity

            if total > 100:
                writer.writerow([
                    product,
                    price,
                    quantity,
                    round(total, 2)
                ])

                written_count += 1

print("Original rows:", original_count)
print("Rows written:", written_count)
print("Created data/cleaned.csv")

# EXERCISE 6: csv.DictReader

dict_total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity

        dict_total_revenue += total

        print(f"{product}: ${total:.2f}")

print(f"DictReader total: ${dict_total_revenue:.2f}")

# csv.reader uses indexes such as row[0] and row[1].
# DictReader uses column names, making code easier to understand when a CSV has many columns.

# EXERCISE 7: Sales summary by product

sales_summary = {}

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity

        sales_summary[product] = sales_summary.get(product, 0) + total

for product in sorted(sales_summary):
    print(f"{product}: ${sales_summary[product]:.2f}")

    # EXERCISE 8: Append mode log

with open("data/run_log.txt", "a") as file:
    timestamp = datetime.now()

    file.write(
        f"{timestamp} | Total Revenue: ${total_revenue:.2f}\n"
    )

print("Run log updated successfully!")