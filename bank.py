balance = 1000   # global variable

def deposit(amount: float):
    global balance
    balance += amount
    print(f"Deposited {amount}, New Balance = {balance}")

def withdraw(amount: float):
    global balance
    if amount <= balance:
        balance -= amount
        print(f"Withdrew {amount}, Remaining Balance = {balance}")
    else:
        print("Insufficient funds!")

deposit(500)
withdraw(300)
withdraw(1500)
