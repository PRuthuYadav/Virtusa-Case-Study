import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
FILE_NAME = os.path.join(BASE_DIR, "data", "expenses.csv")


def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])


def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date == "":
        date = datetime.today().strftime("%Y-%m-%d")
    category = input("Enter category: ").strip()
    amount = float(input("Enter amount: "))
    description = input("Enter description: ").strip()
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
    print("Expense added successfully.")


def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        print("\nAll Expenses:")
        for row in reader:
            print(row)


def monthly_summary():
    month = input("Enter month (YYYY-MM): ").strip()
    total = 0
    category_totals = {}
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Date"].startswith(month):
                amount = float(row["Amount"])
                total += amount
                category = row["Category"]
                category_totals[category] = category_totals.get(category, 0) + amount
    print("\nMonthly Summary")
    print("Total Expense:", total)
    if not category_totals:
        print("No records found for this month.")
        return
    print("\nCategory-wise Spending:")
    for category, amount in category_totals.items():
        print(category, ":", amount)
    highest = max(category_totals, key=category_totals.get)
    print("\nHighest spending category:", highest)
    print("Suggestion: Try reducing spending in", highest, "if possible.")


def show_pie_chart():
    month = input("Enter month (YYYY-MM): ").strip()
    category_totals = {}
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Date"].startswith(month):
                category = row["Category"]
                amount = float(row["Amount"])
                category_totals[category] = category_totals.get(category, 0) + amount
    if not category_totals:
        print("No data found for this month.")
        return
    plt.pie(category_totals.values(), labels=category_totals.keys(), autopct="%1.1f%%")
    plt.title("Expense Breakdown for " + month)
    plt.show()


def menu():
    create_file()
    while True:
        print("\n--- Smart Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Show Pie Chart")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            show_pie_chart()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.")


menu()
