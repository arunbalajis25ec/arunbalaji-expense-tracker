"""Personal Expense Tracker with CSV storage."""

import csv
import os
from datetime import datetime

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


# ---------- Storage ----------
def load_expenses():
    """Read all expenses. Create the file with a header if missing."""
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()
        return []
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        expenses = list(csv.DictReader(f))
    for e in expenses:
        e["amount"] = float(e["amount"])
    return expenses


def save_expense(expense):
    """Append one expense to the CSV file."""
    load_expenses()  # makes sure the file and header exist
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=FIELDS).writerow(expense)


# ---------- Input helpers ----------
def get_date():
    while True:
        text = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("  Invalid date. Example: 2026-12-05")


def get_category():
    for i, name in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {name}")
    while True:
        choice = input("Category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("  Choose a number from the list.")


def get_amount():
    while True:
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("  Enter a number.")
            continue
        if amount < 0:
            print("  Amount cannot be negative.")
            continue
        return amount


# ---------- Features ----------
def add_expense():
    expense = {
        "date": get_date(),
        "category": get_category(),
        "description": input("Description: ").strip(),
        "amount": get_amount(),
    }
    save_expense(expense)
    print("Expense saved!")


def print_table(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print(f"\n{'Date':<12}{'Category':<10}{'Description':<24}{'Amount':>10}")
    print("-" * 56)
    for e in expenses:
        print(f"{e['date']:<12}{e['category']:<10}"
              f"{e['description'][:22]:<24}{e['amount']:>10.2f}")


def filter_expenses(expenses):
    print("Filter by: 1. Category  2. Month")
    choice = input("Choose: ").strip()
    if choice == "1":
        category = get_category()
        result = [e for e in expenses if e["category"] == category]
    elif choice == "2":
        month = input("Month (YYYY-MM): ").strip()
        result = [e for e in expenses if e["date"][:7] == month]
    else:
        print("Invalid choice.")
        return
    print_table(result)


def show_summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    print("\nSpending per category:")
    for category, total in sorted(totals.items()):
        print(f"  {category:<10}{total:>10.2f}")
    print(f"\nGrand total: {sum(totals.values()):.2f}")
    biggest = max(expenses, key=lambda e: e["amount"])
    print(f"Biggest expense: {biggest['description']} "
          f"({biggest['category']}, {biggest['date']}) = {biggest['amount']:.2f}")


# ---------- Main menu ----------
def main():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add  2. View all  3. Filter  4. Summary  5. Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            print_table(load_expenses())
        elif choice == "3":
            filter_expenses(load_expenses())
        elif choice == "4":
            show_summary(load_expenses())
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose 1-5.")


if __name__ == "__main__":
    main()
