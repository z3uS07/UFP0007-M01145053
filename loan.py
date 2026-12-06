from datetime import date, datetime


def find_item(items, serial):
    for item in items:
        if item.get_serial().lower() == serial.lower():
            return item
    return None


def borrow_item(items):
    serial = input("Serial number: ").strip()
    item = find_item(items, serial)

    if item is None:
        print("Equipment not found.")
        return False

    if not item.is_available():
        print("Already borrowed.")
        return False

    student = input("Student identity: ").strip()
    address = input("Student address: ").strip()
    borrow_date = input("Borrow date (YYYY-MM-DD): ").strip()
    deadline = input("Deadline (YYYY-MM-DD): ").strip()

    if student == "" or address == "":
        print("Student details cannot be empty.")
        return False

    try:
        start = datetime.strptime(borrow_date, "%Y-%m-%d").date()
        end = datetime.strptime(deadline, "%Y-%m-%d").date()

        if start > date.today() or end < start:
            print("Invalid dates.")
            return False

    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return False

    if item.borrow(student, address, borrow_date, deadline):
        print("Borrowed successfully.")
        return True

    print("Could not borrow equipment. Check the information entered.")
    return False


def return_item(items):
    serial = input("Serial number: ").strip()
    item = find_item(items, serial)

    if item is None:
        print("Equipment not found.")
        return False

    if item.return_item():
        print("Returned successfully.")
        return True

    print("Already available.")
    return False


def overdue_items(items):
    today = date.today()
    found = False

    for item in items:
        if not item.is_available():
            loan = item.get_loan_info()

            try:
                deadline = datetime.strptime(loan[3], "%Y-%m-%d").date()
            except (ValueError, TypeError):
                print("Invalid saved deadline for:", item.get_serial())
                continue

            if deadline < today:
                print(item.get_details())
                print("Student:", loan[0])
                print("Deadline:", loan[3])
                found = True

    if not found:
        print("No overdue loans.")

