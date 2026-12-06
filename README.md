# Lab Equipment Loan System

## 1. Introduction

The Lab Equipment Loan System is a Python program developed for the UFP0007 Fundamentals of Computing and Software Development module.

The system is designed to manage laboratory equipment and student loans. It allows users to add, view, update, search, borrow and return equipment.

## 2. Features

The program includes the following features:

- Add new equipment.
- View all available equipment and borrowed equipment.
- Update equipment names.
- Search equipment using a serial number or name.
- Borrow equipment by entering student and loan details.
- Return borrowed equipment.
- Check overdue loans.
- Save and load equipment information using a CSV file.
- Validate user input and handle errors.

## 3. Equipment Types

The system currently supports two types of equipment:

- Laptop
- Printer

Both equipment types inherit common attributes and methods from the parent `Equipment` class.

## 4. Project Files

| File | Description |
|---|---|
| `main.py` | Main menu and user interaction |
| `equipment.py` | Equipment, Laptop and Printer classes |
| `loan.py` | Borrowing, returning, searching and overdue loan functions |
| `storage.py` | Saving and loading equipment data |
| `equipment.csv` | Stores equipment and loan records |

## 5. Requirements

- Python 3
- Visual Studio Code or another Python editor (optional)


## 6. How to Run the Program

1. Download or extract the project folder.
2. Open the folder in Visual Studio Code or a terminal.
3. Open the terminal in the project directory.
4. Run the following command:

```bash
python main.py
```

If that command does not work, try:

```bash
py main.py
```

5. The main menu will appear.
6. Enter the number corresponding to the operation you want to perform.

## 7. Data Storage

The system uses a CSV file named `equipment.csv` to store equipment and loan information.

The information is loaded when the program starts and saved when changes are made.

Keep the CSV file in the same project folder as the Python files.

## 8. Input Format

When borrowing equipment, enter the dates using this format:

YYYY-MM-DD

Example:

2026-12-06

Use fictional student information when testing the program.

## 9. Author

**student*** Boodhun Aditya]  
**Module:** UFP0007 – Fundamentals of Computing and Software Development  
**Project:** Individual Software Development Project
