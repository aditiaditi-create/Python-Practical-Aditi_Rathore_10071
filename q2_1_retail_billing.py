# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 2
# Question Number: 2.1 - Modular Retail Inventory & Billing System
import math
from datetime import datetime

import billing_utils as bu

# Nested dictionary inventory: code -> {name, price, stock, category}
inventory = {
    "P101": {"name": "Laptop",     "price": 55000, "stock": 5,  "category": "Electronics"},
    "P102": {"name": "Mouse",      "price": 599,   "stock": 40, "category": "Electronics"},
    "P103": {"name": "Notebook",   "price": 60,    "stock": 200, "category": "Stationery"},
    "P104": {"name": "Pen Pack",   "price": 120,   "stock": 100, "category": "Stationery"},
    "P105": {"name": "Backpack",   "price": 1499,  "stock": 15, "category": "Accessories"},
}
promo_categories = {"Stationery", "Accessories"}   # set of promotional categories


def show_inventory():
    print("\n{:<6}{:<12}{:>10}{:>7}  {}".format("Code", "Name", "Price", "Stock", "Category"))
    for code, item in inventory.items():
        print("{:<6}{:<12}{:>10}{:>7}  {}".format(
            code, item["name"], item["price"], item["stock"], item["category"]))


def add_to_cart(cart):
    code = input("Enter product code: ").strip().upper()
    if code not in inventory:
        print("Invalid product code.")
        return
    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"Invalid quantity. Available stock: {inventory[code]['stock']}")
        return
    cart.append({"code": code, "qty": qty})       # cart is a list of dicts
    print("Added to cart.")


def print_invoice(cart):
    if not cart:
        print("Cart is empty.")
        return
    print("\n" + "=" * 58)
    print("                     INVOICE")
    print("Date/Time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 58)
    subtotal = 0
    purchased_categories = set()
    for entry in cart:
        item = inventory[entry["code"]]
        line = item["price"] * entry["qty"]
        subtotal += line
        purchased_categories.add(item["category"])
        item["stock"] -= entry["qty"]
        print(f"{item['name']:<14}{entry['qty']:>4} x {item['price']:>8} = {line:>12.2f}")

    discount = bu.calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    total = math.ceil(taxable + gst)             # math module: round up
    print("-" * 58)
    print("Subtotal       :", bu.format_currency(subtotal))
    print("Discount       :", bu.format_currency(discount))
    print("GST (18%)      :", bu.format_currency(gst))
    print("Grand Total    :", bu.format_currency(total))
    print("-" * 58)
    print("Unique categories purchased:", sorted(purchased_categories))
    print("Promotional categories bought:", sorted(purchased_categories & promo_categories))
    print("Promo categories not yet tried:", sorted(promo_categories - purchased_categories))
    print("=" * 58)
    cart.clear()


def main():
    cart = []
    while True:
        print("\n1. Show inventory\n2. Add to cart\n3. Generate invoice\n4. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart(cart)
        elif ch == "3":
            print_invoice(cart)
        elif ch == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
