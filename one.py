# ==========================================
# PROJECT: PERSONAL EXPENSE & BUDGET MANAGER
# NAME: PRIYANSHU BURMAN
# ERP: RU-26-02607
# PS NO.: 21
# Language: Python 3
# Libraries: Pandas, CSV, Datetime, OS
# NOTE:- If you dont have pandas library installed, run the following command in your terminal:
# pip install pandas
# ==========================================

import pandas as pd
import os
from datetime import datetime

# CSV file to store expenses permanently
FILE = "expenses.csv"

# Load existing expenses or create an empty DataFrame
if os.path.exists(FILE) and os.path.getsize(FILE) > 0:
    df = pd.read_csv(FILE)
else:
    df = pd.DataFrame(columns=["Date", "Category", "Amount"])

# Initialize monthly budget
budget = 0


# ==========================================
# FUNCTION 1: SET MONTHLY BUDGET
# ==========================================

def set_budget():
    global budget

    try:
        amount = float(input("Enter your monthly budget: "))

        if amount <= 0:
            print("Invalid budget! Enter a positive amount.")
        else:
            budget = amount
            print("Monthly budget set successfully!")

    except ValueError:
        print("Invalid input! Please enter a number.")


# ==========================================
# FUNCTION 2: ADD NEW EXPENSE
# ==========================================

def add_expense():
    global df

    # Take expense date from user
    date = input("Enter date (YYYY-MM-DD): ")

    # Validate date format
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")
        return

    # Take category and amount
    category = input("Enter expense category: ").strip()

    if category == "":
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter expense amount: "))

        # Amount must be positive
        if amount <= 0:
            print("Invalid amount! Enter a positive number.")
            return

    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    # Store expense using a dictionary
    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount
    }

    # Add new expense to Pandas DataFrame
    df = pd.concat(
        [df, pd.DataFrame([expense])],
        ignore_index=True
    )

    # Save updated data into CSV file
    df.to_csv(FILE, index=False)

    print("\nExpense saved successfully!")
    print("Date:", date)
    print("Category:", category)
    print("Amount:", amount)


# ==========================================
# FUNCTION 3: CATEGORY-WISE SUMMARY
# ==========================================

def category_summary():

    if df.empty:
        print("No expenses available!")
        return

    month = input("Enter month (YYYY-MM): ")

    # Validate month format
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month! Use YYYY-MM.")
        return

    # Convert dates and filter expenses by month
    dates = pd.to_datetime(df["Date"], errors="coerce")
    monthly_df = df[dates.dt.strftime("%Y-%m") == month]

    if monthly_df.empty:
        print("No expenses found for this month!")
        return

    # Calculate category-wise spending using groupby
    summary = monthly_df.groupby("Category")["Amount"].sum()

    print("\n====== CATEGORY-WISE SUMMARY ======")
    print(summary.to_string())
    print("===================================")


# ==========================================
# FUNCTION 4: MONTHLY EXPENSE REPORT
# ==========================================

def monthly_report():

    if budget <= 0:
        print("Please set your monthly budget first!")
        return

    month = input("Enter month (YYYY-MM): ")

    # Validate month
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month! Use YYYY-MM.")
        return

    # Select expenses of the given month
    dates = pd.to_datetime(df["Date"], errors="coerce")
    monthly_df = df[dates.dt.strftime("%Y-%m") == month]

    # Calculate total spending
    total = monthly_df["Amount"].sum()

    # Calculate remaining budget
    remaining = budget - total

    # Calculate percentage of budget used
    percentage = (total / budget) * 100

    print("\n===================================")
    print("          MONTHLY REPORT")
    print("===================================")

    print("Month:", month)
    print("Monthly Budget: Rs.", budget)
    print("Total Spent: Rs.", total)
    print("Remaining Budget: Rs.", remaining)
    print("Budget Used:", round(percentage, 2), "%")

    # Display warning messages
    if percentage > 100:
        print("\nALERT: BUDGET EXCEEDED!")
    elif percentage >= 80:
        print("\nWARNING: 80% OF YOUR BUDGET IS USED!")
    else:
        print("\nBudget is under control!")

    print("===================================")


# ==========================================
# MAIN MENU
# ==========================================

while True:

    print("\n")
    print("===================================")
    print("     PERSONAL EXPENSE MANAGER")
    print("===================================")

    print("1. Set Monthly Budget")
    print("2. Add Expense")
    print("3. Category-wise Summary")
    print("4. Monthly Expense Report")
    print("5. Exit")

    print("===================================")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        set_budget()

    elif choice == "2":
        add_expense()

    elif choice == "3":
        category_summary()

    elif choice == "4":
        monthly_report()

    elif choice == "5":
        print("\nThank you for using Personal Expense Manager!")
        break

    else:
        print("Invalid choice! Please select between 1 and 5.")

Mentored by - @satyaprakashsethy
