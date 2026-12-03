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
    choice = input("Type: ")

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