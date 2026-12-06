import csv
from equipment import Laptop, Printer


file_name = "equipment.csv"


def save_data(items):
    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)

        for item in items:
            loan = item.get_loan_info()

            if item.is_available():
                status = "Available"
            else:
                status = "Borrowed"

            if isinstance(item, Laptop):
                kind = "Laptop"
            else:
                kind = "Printer"

            writer.writerow([
                item.get_serial(),
                item.get_name(),
                kind,
                status,
                loan[0],
                loan[1],
                loan[2],
                loan[3]
            ])


def load_data():
    items = []

    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) != 8:
                    continue

                serial = row[0]
                name = row[1]
                kind = row[2]
                status = row[3]

                if status not in ("Available", "Borrowed"):
                    continue

                try:
                    if kind == "Laptop":
                        item = Laptop(serial, name)
                    elif kind == "Printer":
                        item = Printer(serial, name)
                    else:
                        continue

                except ValueError:
                    continue

                if status == "Borrowed":
                    if not item.set_loan_info(row[4], row[5], row[6], row[7]):
                        continue

                items.append(item)

    except FileNotFoundError:
        print("No saved data. Starting with an empty list.")

    return items
