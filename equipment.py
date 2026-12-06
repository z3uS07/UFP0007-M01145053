from datetime import datetime


class Equipment:
    def __init__(self, serial, name):
        if not isinstance(serial, str) or not serial.strip():
            raise ValueError("Serial number cannot be empty.")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Equipment name cannot be empty.")

        self.__serial = serial.strip()
        self.__name = name.strip()
        self.__available = True
        self.__student = ""
        self.__address = ""
        self.__borrow_date = ""
        self.__deadline = ""

    def get_serial(self):
        return self.__serial

    def get_name(self):
        return self.__name

    def set_name(self, name):
        if not isinstance(name, str) or not name.strip():
            return False

        self.__name = name.strip()
        return True

    def is_available(self):
        return self.__available

    def borrow(self, student, address, borrow_date, deadline):
        if not self.__available:
            return False

        if not all(isinstance(value, str) and value.strip()
                   for value in (student, address, borrow_date, deadline)):
            return False

        try:
            start = datetime.strptime(borrow_date, "%Y-%m-%d").date()
            end = datetime.strptime(deadline, "%Y-%m-%d").date()
        except ValueError:
            return False

        if start > datetime.today().date() or end < start:
            return False

        self.__available = False
        self.__student = student.strip()
        self.__address = address.strip()
        self.__borrow_date = borrow_date
        self.__deadline = deadline

        return True

    def return_item(self):
        if not self.__available:
            self.__available = True
            self.__student = ""
            self.__address = ""
            self.__borrow_date = ""
            self.__deadline = ""
            return True

        return False

    def get_loan_info(self):
        return self.__student, self.__address, self.__borrow_date, self.__deadline

    def set_loan_info(self, student, address, borrow_date, deadline):
        if not all(isinstance(value, str) and value.strip()
                   for value in (student, address, borrow_date, deadline)):
            return False

        try:
            start = datetime.strptime(borrow_date, "%Y-%m-%d").date()
            end = datetime.strptime(deadline, "%Y-%m-%d").date()
        except ValueError:
            return False

        if start > datetime.today().date() or end < start:
            return False

        self.__student = student.strip()
        self.__address = address.strip()
        self.__borrow_date = borrow_date
        self.__deadline = deadline
        self.__available = False

        return True

    def get_details(self):
        status = "Available" if self.__available else "Borrowed"
        return self.__serial + " | " + self.__name + " | " + status


class Laptop(Equipment):
    def get_details(self):
        return "Laptop | " + super().get_details()


class Printer(Equipment):
    def get_details(self):
        return "Printer | " + super().get_details()
