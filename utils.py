import json
from datetime import datetime

FILE_NAME = "expenses.json"


# LOAD EXPENSES
def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []


# SAVE EXPENSES
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# ADD EXPENSE
def add_expense(expenses):
    category = input("Enter category: ")
    
    try:
        amount = float(input("Enter amount: ₹"))
    except:
        print("Invalid amount!")
        return

    expense = {
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("\n✅ Expense Added Successfully!\n")


# VIEW EXPENSES
def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.\n")
        return

    print("\n===== ALL EXPENSES =====\n")

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. "
            f"{expense['category']} -> "
            f"₹{expense['amount']} | "
            f"{expense['date']}"
        )

    print()


# TOTAL SPENDING
def show_total(expenses):
    total = sum(expense["amount"] for expense in expenses)

    print(f"\n💰 Total Spending: ₹{total}\n")


# CATEGORY SUMMARY
def category_summary(expenses):
    summary = {}

    for expense in expenses:
        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    print("\n===== CATEGORY SUMMARY =====\n")

    for category, amount in summary.items():
        print(f"{category}: ₹{amount}")

    print()


# DELETE EXPENSE
def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        choice = int(input("Enter expense number to delete: "))

        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)

            save_expenses(expenses)

            print(
                f"\n❌ Deleted: "
                f"{removed['category']} ₹{removed['amount']}\n"
            )
        else:
            print("\nInvalid choice!\n")

    except:
        print("\nPlease enter a valid number.\n")