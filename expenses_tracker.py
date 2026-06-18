import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])


def add_expense():
    print("\n========== ADD EXPENSE ==========")

    category = input("Enter Category: ")
    description = input("Enter Description: ")

    try:
        amount = float(input("Enter Amount: ₹"))
    except ValueError:
        print("Invalid amount entered!")
        return

    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("Expense Added Successfully!")


def view_expenses():
    print("\n========== ALL EXPENSES ==========")

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                print("{:<20} {:<15} {:<25} {:<10}".format(*row))

    except FileNotFoundError:
        print("No expense records found.")


def calculate_total():
    total = 0

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            next(reader)

            for row in reader:
                total += float(row[3])

        print(f"\nTotal Expense: ₹{total:.2f}")

    except FileNotFoundError:
        print("Expense file not found.")


def search_category():
    category_name = input("\nEnter Category Name: ")

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        print("\nMatching Records:\n")

        for row in reader:
            if row[1].lower() == category_name.lower():
                print(row)
                found = True

    if not found:
        print("No matching records found.")


def monthly_summary():
    monthly_total = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            month = row[0][:7]

            if month not in monthly_total:
                monthly_total[month] = 0

            monthly_total[month] += float(row[3])

    print("\n========== MONTHLY SUMMARY ==========")

    for month, amount in monthly_total.items():
        print(f"{month} : ₹{amount:.2f}")


def delete_expense():
    view_expenses()

    description = input(
        "\nEnter Description of Expense to Delete: ")

    rows = []

    deleted = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) > 2 and row[2] == description:
                deleted = True
                continue

            rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    if deleted:
        print("Expense Deleted Successfully!")
    else:
        print("Expense Not Found!")


def main():
    initialize_file()

    while True:

        print("\n")
        print("===================================")
        print("      EXPENSE TRACKER SYSTEM")
        print("===================================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expense")
        print("4. Search By Category")
        print("5. Monthly Summary")
        print("6. Delete Expense")
        print("7. Exit")
        print("===================================")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_total()

        elif choice == "4":
            search_category()

        elif choice == "5":
            monthly_summary()

        elif choice == "6":
            delete_expense()

        elif choice == "7":
            print("\nThank You For Using Expense Tracker!")
            break

        else:
            print("Invalid Choice! Try Again.")


if __name__ == "__main__":
    main() 