expenses = []

def add_expense():
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")

        if amount <= 0:
            raise ValueError("Amount must be positive")

        expenses.append({
            "amount": amount,
            "category": category
        })

        print("Expense added!")

    except ValueError as e:
        print("Error:", e)
        raise

def show_expenses():
    for expense in expenses:
        print(expense["category"])
        print("Amount: ", expense["amount"])

def total_expense():
    total = sum(item["amount"] for item in expenses)
    print("Last expense:", expenses)
    print("Total Expense:", total)

add_expense()
add_expense()
show_expenses()
total_expense()