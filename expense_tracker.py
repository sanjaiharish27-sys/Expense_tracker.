
import csv
from datetime import datetime

# Store expenses as dictionaries
expenses = []

# Add a new expense
def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")

    try:
        datetime.strptime(date, "%d-%m-%Y")
    except ValueError:
        print("Invalid date! Please try again.")
        return

    category = input("Enter expense category: ")

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount!")
        return

    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!")


# Display all expenses
def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(expense)


# Calculate category-wise totals
def category_totals():
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    print("\nCategory-wise Spending:")

    for category, total in totals.items():
        print(category, ":", total)


# Save expenses to CSV
def save_to_csv():
    with open("expenses.csv", "w", newline="") as file:
        fieldnames = ["date", "category", "amount"]

        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved to expenses.csv")


# Main menu
while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category-wise Total")
    print("4. Save to CSV")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        category_totals()
    elif choice == "4":
        save_to_csv()
    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice!")
