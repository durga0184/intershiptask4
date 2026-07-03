import csv

products = [
    ["Laptop", "₹55,000", "4.7"],
    ["Smartphone", "₹25,000", "4.5"],
    ["Headphones", "₹2,500", "4.3"],
    ["Keyboard", "₹1,200", "4.4"],
    ["Mouse", "₹800", "4.2"]
]

with open("products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Product Name", "Price", "Rating"])
    writer.writerows(products)

print("CSV file created successfully!")