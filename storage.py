# Import CSV tools and equipment classes
import csv
from equipment import Laptop, Printer

# CSV file used to store equipment
file_name = "equipment.csv"


# Save equipment to the CSV file
def save_data(items):
    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)

        # Save each equipment item
        for item in items:
            loan = item.get_loan_info()

            # Get availability status
            if item.is_available():
                status = "Available"
            else:
                status = "Borrowed"

            # Get equipment type
            if isinstance(item, Laptop):
                kind = "Laptop"
            else:
                kind = "Printer"

            # Write data to the file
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


# Load equipment from the CSV file
def load_data():
    items = []

    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.reader(file)

            # Read each saved row
            for row in reader:
                if len(row) != 8:
                    continue

                serial = row[0]
                name = row[1]
                kind = row[2]
                status = row[3]

                # Create the correct equipment object
                if kind == "Laptop":
                    item = Laptop(serial, name)
                elif kind == "Printer":
                    item = Printer(serial, name)
                else:
                    continue

                # Restore loan information
                if status == "Borrowed":
                    item.set_loan_info(row[4], row[5], row[6], row[7])

                items.append(item)

    # Start with an empty list if file does not exist
    except FileNotFoundError:
        print("No saved data. Starting with an empty list.")

    return items