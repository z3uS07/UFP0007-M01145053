from datetime import date, datetime


def find_item(items, serial):
    for item in items:
        if item.get_serial().lower() == serial.lower():
            return item
    return None


def borrow_item(items):
    serial = input("Serial number: ")
    item = find_item(items, serial)

    if item is None:
        print("Equipment not found.")
        return False

    if not item.is_available():
        print("Already borrowed.")
        return False

    student = input("Student identity: ")
    address = input("Student address: ")
    borrow_date = input("Borrow date (YYYY-MM-DD): ")
    deadline = input("Deadline (YYYY-MM-DD): ")

    try:
        start = datetime.strptime(borrow_date, "%Y-%m-%d").date()
        end = datetime.strptime(deadline, "%Y-%m-%d").date()

        if start > date.today() or end < start:
            print("Invalid dates.")
            return False

    except ValueError:
        print("Invalid date format.")
        return False

    if item.borrow(student, address, borrow_date, deadline):
        print("Borrowed successfully.")
        return True

    return False
