

from billing import print_bill

def load_events():
    events = []

    with open("event.txt", "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            name, price = line.split("|")

            events.append({
                "name": name,
                "price": float(price)
            })

    
            name, price = line.strip().split("|")


    return events


def display_menu(events):
    print("\n===== COLLEGE FEST EVENTS =====")

    for i, event in enumerate(events, start=1):
        print(f"{i}. {event['name']} - Rs. {event['price']:.2f}")

    print("0. Generate Bill")


def main():
    events = load_events()
    cart = []

    print("WELCOME TO EVENT BILL GENERATOR")

    while True:
        display_menu(events)

        try:
            choice = int(input("\nSelect an item: "))

            if choice == 0:
                break

            if choice < 1 or choice > len(events):
                print("Invalid selection! Try again.")
                continue

            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be a positive whole number.")
                continue

            selected_event = events[choice - 1]

            cart.append({
                "name": selected_event["name"],
                "price": selected_event["price"],
                "quantity": quantity
            })

            print("Item added successfully!")

        except ValueError:
            print("Please enter a valid whole number.")

    if cart:
        print_bill(cart)
    else:
        print("No items selected. Bill not generated.")


if __name__ == "__main__":
    main()
