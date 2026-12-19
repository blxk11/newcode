balance = 5000

def deposit():
    
    global balance
    try:
        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            raise ValueError("Amount must be positive")

        balance = balance +  amount
        print("Deposit successful!")

    except ValueError as e:
        print("Error:", e)
        
        

def withdraw():
    global balance
    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            raise ValueError("Invalid amount")

        if amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            print("Withdrawal successful!")

    except ValueError as e:
        print("Error:", e)
        
def check_balance():
    account = {"balance": balance}
    print("Current Balance:", account["balance"])
    print("Currency:", "INR")

while True:
    print("\n1.Deposit 2.Withdraw 3.Balance 4.Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            deposit()
        elif choice == 2:
            withdraw()
        elif choice == 3:
            check_balance()
        elif choice == 4:
            break
        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter a valid number")
        
