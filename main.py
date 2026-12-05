
from equipment import Laptop, Printer
from loan import borrow_item, return_item, find_item, overdue_items
from storage import save_data, load_data

items = load_data()


def add_item():
    serial = input("Serial number: ").strip()
    name = input("Equipment name: ").strip()

    if serial == "" or name == "":
        print("Information cannot be empty.")
        return

    if find_item(items, serial):
        print("Serial number already exists.")
        return

    print("1. Laptop")
    print("2. Printer")
    choice = input("Type: ").strip()

    if choice == "1":
        item = Laptop(serial, name)
    elif choice == "2":
        item = Printer(serial, name)
    else:
        print("Invalid choice.")
        return

    items.append(item)
    save_data(items)
    print("Equipment added.")


def view_items():
    if not items:
        print("No equipment found.")
        return

    for item in items:
        print(item.get_details())


def search_item():
    search = input("Enter serial number or name: ").strip().lower()

    if search == "":
        print("Please enter a serial number or name.")
        return

    found = False

    for item in items:
        if search in item.get_serial().lower() or search in item.get_name().lower():
            print(item.get_details())
            found = True

    if not found:
        print("Equipment not found.")


def update_item():
    serial = input("Serial number: ").strip()
    item = find_item(items, serial)

    if item is None:
        print("Equipment not found.")
        return

    if not item.is_available():
        print("Cannot update borrowed equipment.")
        return

    name = input("New equipment name: ").strip()

    if name == "":
        print("Name cannot be empty.")
        return

    item.set_name(name)
    save_data(items)
    print("Name updated.")


while True:
    print("\n===== EQUIPMENT LOAN SYSTEM =====")
    print("1. Add equipment")
    print("2. View equipment")
    print("3. Update equipment")
    print("4. Search equipment")
    print("5. Borrow equipment")
    print("6. Return equipment")
    print("7. Overdue loans")
    print("8. Exit")

    choice = input("Choice: ").strip()

    if choice == "1":
        add_item()

    elif choice == "2":
        view_items()

    elif choice == "3":
        update_item()

    elif choice == "4":
        search_item()

    elif choice == "5":
        if borrow_item(items):
            save_data(items)

    elif choice == "6":
        if return_item(items):
            save_data(items)

    elif choice == "7":
        overdue_items(items)

    elif choice == "8":
        save_data(items)
        print("Data saved. Goodbye!")
        break

    else:
        print("Invalid choice.")
