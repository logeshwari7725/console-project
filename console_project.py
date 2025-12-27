import datetime
import random

# Step 1: Predefined inventory (Item Name: [Price, Stock])
inventory = {
    "Apple": [50, 20],
    "Banana": [10, 50],
    "Milk": [30, 15],
    "Bread": [40, 10],
    "Eggs": [6, 100],
    "Rice": [80, 25],
    "Oil": [150, 10],
    "Soap": [25, 30]
}

print(" Welcome to logi Smart Shop Bill Generator!!!! \n")

# Step 2: Customer details
customer_name = input("Enter customer name: ")
bill_number = random.randint(1000, 9999)
now = datetime.datetime.now()
date_time = now.strftime("%d-%m-%Y %H:%M:%S")

# Step 3: Display available items
print("\n Available Items:\n")
print(f"{'Item':<15}{'Price(₹)':<10}{'Stock':<10}")
print("-" * 35)
for item, (price, stock) in inventory.items():
    print(f"{item:<15}{price:<10}{stock:<10}")
print("-" * 35)

# # Step 4: User selects items
items, prices, quantities = [], [], []

while True:
    name = input("\nEnter item to add (or type 'done' to finish): ").capitalize()
    if name.lower() == 'done':
        break
    if name not in inventory:
        print(" Item not found in inventory!")
        continue
    qty = int(input(f"Enter quantity for {name}: "))

    if qty > inventory[name][1]:
        print(f" Only {inventory[name][1]} available in stock!")
        continue

    # Update stock
    inventory[name][1] -= qty
    items.append(name)
    prices.append(inventory[name][0])
    quantities.append(qty)
#
# Step 5: Tax and discount
print("\nAvailable Tax Rates: 5%, 12%, 18%")
tax_choice = float(input("Enter GST rate (e.g., 5 or 12 or 18): ")) / 100

subtotal = sum(prices[i] * quantities[i] for i in range(len(items)))
tax = subtotal * tax_choice
total_before_discount = subtotal + tax
discount = 0
if total_before_discount > 1000: # your purchase amount  is  if greaterthen 1000,so if you get discount 0.10%.
    discount = total_before_discount * 0.10
final_total = total_before_discount - discount

# Step 6: Create bill
bill_content = []
bill_content.append("="*50)
bill_content.append(" Smart Shop Bill – Inventory Edition")
bill_content.append("="*50)
bill_content.append(f"Bill No.: {bill_number}")
bill_content.append(f"Customer: {customer_name}")
bill_content.append(f"Date: {date_time}")
bill_content.append("-"*50)
bill_content.append(f"{'Item':<15}{'Qty':<5}{'Price':<10}{'Total':<10}")
bill_content.append("-"*50)

for i in range(len(items)):
    total_item = prices[i] * quantities[i]
    bill_content.append(f"{items[i]:<15}{quantities[i]:<5}₹{prices[i]:<9.2f}₹{total_item:<9.2f}")

bill_content.append("-"*50)
bill_content.append(f"{'Subtotal':<30} ₹{subtotal:.2f}")
bill_content.append(f"{f'Tax ({int(tax_choice*100)}%)':<30} ₹{tax:.2f}")
if discount > 0:
    bill_content.append(f"{'Discount (10%)':<30} -₹{discount:.2f}")
bill_content.append(f"{'Grand Total':<30} ₹{final_total:.2f}")
bill_content.append("="*50)
bill_content.append("Thank you for shopping with us!")
bill_content.append("="*50)

# Step 7: Print bill
for line in bill_content:
    print(line)

# Step 8: Save bill
filename = f"{customer_name}bill{bill_number}.txt"
with open(filename, "w", encoding="utf-8") as file:
    for line in bill_content:
        file.write(line + "\n")

print(f"\n Bill saved successfully as '{filename}'!")

# Step 9: Display updated stock
print("\n Updated Inventory After Purchase:")
print(f"{'Item':<15}{'Price(₹)':<10}{'Stock':<10}")
print("-"*35)
for item, (price, stock) in inventory.items():
    print(f"{item:<15}{price:<10}{stock:<10}")











