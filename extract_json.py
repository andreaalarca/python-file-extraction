import json
try:

    with open("data/customer.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    found = False

    for row in data:
        if "total_sales" not in row:
            print("Missing total_sales key:", row)
            continue

        if row["total_sales"] >= 1500:
            print(row)
            found = True

    if not found:
        print("No customers found with total_sales >= 1500")

except FileNotFoundError:
    print("Error: data/customer.json does not exist.")

except json.JSONDecodeError:
    print("Error: customer.json is not valid JSON.")

except KeyError as error:
    print("Error: Missing key:", error)