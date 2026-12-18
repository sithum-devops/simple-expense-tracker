import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"


def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Description", "Amount"])


def add_expense():
    category = input("Category (e.g., Food, Transport, Bills): ").strip()
    description = input("Description: ").strip()
    amount_input = input("Amount: ").strip()

    try:
        amount = float(amount_input)
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date.today().isoformat(), category, description, f"{amount:.2f}"])

    print("Expense saved.")


def view_expenses():
    with open(FILE_NAME, "r") as f:
        reader = list(csv.reader(f))

    if len(reader) <= 1:
        print("\nNo expenses recorded yet.")
        return

    total = 0.0
    print("\n--- Expense History ---")
    for row in reader[1:]:
        print(f"{row[0]} | {row[1]:<12} | {row[2]:<20} | {row[3]}")
        total += float(row[3])

    print(f"-----------------------\nTotal Spent: {total:.2f}")


def main():
    init_file()

    while True:
        print("\n1. Add Expense  2. View Expenses  3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()