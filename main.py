import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

class ExpenseTracker:

    def __init__(self):
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Category", "Amount", "Description"])

    def add_expense(self):
        date = datetime.now().strftime("%Y-%m-%d")
        category = input("Enter category (Food/Travel/Bills/etc): ")
        
        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Invalid amount!")
            return
        
        description = input("Enter description: ")

        with open(FILE_NAME, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, description])

        print("✅ Expense added successfully!\n")

    def view_expenses(self):
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
        print()

    def filter_by_category(self):
        category = input("Enter category to filter: ")
        with open(FILE_NAME, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Category"].lower() == category.lower():
                    print(row)
        print()

    def monthly_summary(self):
        month = input("Enter month (YYYY-MM): ")
        total = 0
        with open(FILE_NAME, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Date"].startswith(month):
                    total += float(row["Amount"])
        print(f"Total expense for {month}: ₹{total}\n")

    def delete_expense(self):
        rows = []
        with open(FILE_NAME, mode='r') as file:
            reader = list(csv.reader(file))
        
        for index, row in enumerate(reader):
            print(index, row)

        try:
            delete_index = int(input("Enter index to delete: "))
            reader.pop(delete_index)
        except:
            print("Invalid index!")
            return

        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(reader)

        print("🗑 Expense deleted!\n")


def main():
    tracker = ExpenseTracker()

    while True:
        print("====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter by Category")
        print("4. Monthly Summary")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.filter_by_category()
        elif choice == "4":
            tracker.monthly_summary()
        elif choice == "5":
            tracker.delete_expense()
        elif choice == "6":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!\n")


if __name__ == "__main__":
    main()