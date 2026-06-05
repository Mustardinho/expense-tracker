import sys
import os
import json
from datetime import datetime
from pathlib import Path
import calendar

FILE_NAME = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE_NAME):
        Path("expenses.json").touch()
        print("JSON succesfully created")
        return []
    
    with open(FILE_NAME, 'r') as f:
        try:
            expenses = json.load(f)
            return expenses
        except json.JSONDecodeError:
            return []

def save_expenses(expenses):
    with open(FILE_NAME, 'w') as f:
        json.dump(expenses, f, indent=4)

def add_expense(desc, amount):
    expenses = load_expenses()

    if len(expenses) == 0:
        new_id = 1
    else:
        new_id = expenses[-1]['ID'] + 1

    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "ID": new_id,
        "Date": date,
        "Description": desc,
        "Amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"New expense added succsessfully (ID: {new_id})")

def delete_expense(expense_id):
    expenses = load_expenses()

    saved_expenses = []
    exp_found = False

    for exp in expenses:
        if exp['ID'] != int(expense_id):
            saved_expenses.append(exp)
        else:
            exp_found = True
    
    if exp_found:
        save_expenses(saved_expenses)
        print(f"Expense with ID: {expense_id} have been succsessfully deleted")
    else:
        print(f"Error: Expense with ID {expense_id} not found")

def update_expense(desc, amount, expense_id):
    expenses = load_expenses()

    exp_found = False

    for exp in expenses:
        if exp['ID'] == expense_id:
            exp['Description'] = desc
            exp['Amount'] = float(amount)
            break

    if exp_found:
        save_expenses(expenses)
        print(f"Expense with ID: {expense_id} have been succsessfully updated")
    else:
        print(f"Error: Expense with ID {expense_id} not found")

def list_expenses():
    expenses = load_expenses()

    for exp in expenses:
        print(f"ID: {exp['ID']} | Date: {exp['Date']} | Description: {exp['Description']} | Amount: {exp['Amount']}")

def summary_expenses():
    expenses = load_expenses()
    total = 0.0

    for exp in expenses:
        total += float(exp['Amount'])
    
    print(f"Your total expenses are: ${total}")

def summary_expenses_by_month(month):
    expenses = load_expenses()

    total = 0.0
    month_int = int(month)

    for exp in expenses:
        expense_month = int(exp['Date'].split('-')[1])

        if expense_month == month_int:
            total += float(exp['Amount'])
    
    month_name = calendar.month_name[month_int]

    print(f"Total expenses for month {month_name}: ${total}")

def main():
    if len(sys.argv) < 2:
        print("Usage: expense-tracker.py <command> [arguments]")
        return
    
    command = sys.argv[1]

    if command == "add":
        try:
            desc_index = sys.argv.index("--description") + 1
            amount_index = sys.argv.index("--amount") + 1

            desc = sys.argv[desc_index]
            amount = sys.argv[amount_index]

            if float(amount) < 0:
                print("Error: Amount cannot be negative")
            else:
                add_expense(desc, amount)
        except ValueError:
            print("Usage: expense-tracker.py add --description <text> --amount <number>")

    elif command == "list":
        list_expenses()

    elif command == "summary":
        if len(sys.argv) == 4 and sys.argv[2] == "--month":
            try:
                month = int(sys.argv[3])

                if month < 1 or month > 12:
                    print("Error: Month must be between 1 and 12")
                else:
                    summary_expenses_by_month(month)
            except ValueError:
                print("Error: Month must be a number")
        elif len(sys.argv) == 2:
            summary_expenses()
        else:
            print("Usage: python expense-tracker.py summary [--month <number>]")

    elif command == "delete":
        try:
            # Look specifically for the --id flag
            id_index = sys.argv.index("--id") + 1
            exp_id = sys.argv[id_index]
            
            delete_expense(exp_id)
        except ValueError:
            print("Usage: expense-tracker.py delete --id <number>")

    elif command == "update":
        try:
            # Find the indices for all three required flags
            id_index = sys.argv.index("--id") + 1
            desc_index = sys.argv.index("--description") + 1
            amount_index = sys.argv.index("--amount") + 1

            # Extract the values
            exp_id = int(sys.argv[id_index])
            desc = sys.argv[desc_index]
            amount = sys.argv[amount_index]

            if float(amount) < 0:
                print("Error: Amount cannot be negative")
            else:
                update_expense(desc, amount, exp_id)
        except ValueError:
            print("Usage: expense-tracker.py update --id <number> --description <text> --amount <number>")

if __name__ == "__main__":
    main()