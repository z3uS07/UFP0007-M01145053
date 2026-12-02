class Equipment:
    def __init__(self, serial, name):
        self.__serial = serial
        self.__name = name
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
        self.__name = name

    def is_available(self):
        return self.__available

    def borrow(self, student, address, borrow_date, deadline):
        if self.__available:
            self.__available = False
            self.__student = student
            self.__address = address
            self.__borrow_date = borrow_date
            self.__deadline = deadline
            return True
        return False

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
        self.__student = student
        self.__address = address
        self.__borrow_date = borrow_date
        self.__deadline = deadline
        self.__available = False

    def get_details(self):
        status = "Available" if self.__available else "Borrowed"
        return self.__serial + " | " + self.__name + " | " + status


class Laptop(Equipment):
    def get_details(self):
        return "Laptop | " + super().get_details()


class Printer(Equipment):
    def get_details(self):
        return "Printer | " + super().get_details()