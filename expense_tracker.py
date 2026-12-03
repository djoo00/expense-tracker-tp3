expenses = []


def add_expense():
    name = input("Expense name: ")
    amount = float(input("Amount: "))
    expenses.append({"name": name, "amount": amount})
    print("Expense added.")


def show_expenses():
    if len(expenses) == 0:
        print("No expenses.")
        return
    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['name']} : {e['amount']:.2f}")


def show_total():
    total = sum(e["amount"] for e in expenses)
    print(f"Total: {total:.2f}")


def delete_expense():
    if len(expenses) == 0:
        print("No expenses to delete.")
        return
    show_expenses()
    number = input("Number of the expense to delete: ")
    if not number.isdigit() or not 1 <= int(number) <= len(expenses):
        print("Invalid number.")
        return
    removed = expenses.pop(int(number) - 1)
    print(f"{removed['name']} deleted.")


def show_average():
    if len(expenses) == 0:
        print("No expenses: average is 0.00")
        return
    average = sum(e["amount"] for e in expenses) / len(expenses)
    print(f"Average: {average:.2f}")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")

        choice = input("Choose an option: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            show_average()
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
