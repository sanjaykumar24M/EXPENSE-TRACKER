import csv
from datetime import datetime

FILE_NAME = "expenses.csv"


def add_expense(item, amount, category):
    date = datetime.now().strftime("%Y-%m-%d")
    with open(FILE_NAME, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([date, item, category, f"{amount:.2f}"])
    print(f"Added: {item} (₹{amount:.2f}) under {category}")


def view_expenses():
    try:
        with open(FILE_NAME, mode="r", encoding="utf-8") as file:
            reader = csv.reader(file)
            total = 0.0
            print("\n--- Expense History ---")
            for row in reader:
                if len(row) == 4:
                    print(f"{row[0]} | {row[1]} ({row[2]}): ₹{row[3]}")
                    total += float(row[3])
            print(f"Total Spent: ₹{total:.2f}\n")
    except FileNotFoundError:
        print("No expenses recorded yet.\n")


def main():
    while True:
        choice = input("1. Add Expense  2. View All  3. Exit\nChoose: ").strip()
        if choice == "1":
            item = input("Item name: ").strip()
            try:
                amount = float(input("Amount (₹): ").strip())
            except ValueError:
                print("Invalid amount. Please enter a number.\n")
                continue
            category = input("Category (Food/Travel/Other): ").strip() or "Other"
            add_expense(item, amount, category)
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
