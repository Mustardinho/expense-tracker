# Expense Tracker CLI

A simple command-line interface (CLI) application to manage your personal finances. This application allows you to add, update, delete, view, and summarize your daily expenses. All data is automatically saved to a local JSON file.

---

## ⚙️ Setup

1. Make sure you have Python installed on your system.
2. Save the application code in a file named `expense-tracker.py`.
3. Open your terminal (or command prompt) and navigate to the folder containing the script.

*Note: The first time you run a command, the app will automatically create an `expenses.json` file in the same folder to store your data.*

---

## 🛠️ Commands and Usage

### 1. Add an Expense
Add a new expense to your tracker. You must provide a description and a positive amount.

**Syntax:**
`python expense-tracker.py add --description "<text>" --amount <number>`

**Example:**
```bash
$ python expense-tracker.py add --description "Lunch" --amount 20
# New expense added successfully (ID: 1)

$ python expense-tracker.py add --description "Dinner" --amount 10
# New expense added successfully (ID: 2)
```

Project link: https://roadmap.sh/projects/expense-tracker
