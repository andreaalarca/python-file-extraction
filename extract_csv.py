import csv

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["order_id"])
        print(row["customer_name"])
        print(row["total_sales"])