
def calculate_subtotal(cart):
    subtotal = 0

    for item in cart:
        subtotal += item["price"] * item["quantity"]

    return round(subtotal, 2)


def calculate_tax(subtotal):
    tax = subtotal * 0.05
    return round(tax, 2)


def calculate_charges(subtotal):
    charges = 20
    return round(charges, 2)


def print_bill(cart):
    print("\n" + "=" * 55)
    print("              COLLEGE FEST BILL")
    print("=" * 55)

    print(f"{'Item':<27}{'Qty':<6}{'Price':<10}{'Total'}")
    print("-" * 55)

    for item in cart:
        total = item["price"] * item["quantity"]

        print(f"{item['name']:<27}"
              f"{item['quantity']:<6}"
              f"{item['price']:<10.2f}"
              f"{total:.2f}")

    subtotal = calculate_subtotal(cart)
    tax = calculate_tax(subtotal)
    charges = calculate_charges(subtotal)
    grand_total = round(subtotal + tax + charges, 2)

    print("-" * 55)
    print(f"Subtotal          : Rs. {subtotal:.2f}")
    print(f"Tax (5%)          : Rs. {tax:.2f}")
    print(f"Additional Charges: Rs. {charges:.2f}")
    print("-" * 55)
    print(f"Grand Total       : Rs. {grand_total:.2f}")
    print("=" * 55)
    print("       Thank you for registering!")
    print("=" * 55)
