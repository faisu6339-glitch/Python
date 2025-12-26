balance = 10000
amount = int(input("Enter the amount to be withdrawn: "))

if amount <= 0:
    print("❌ Enter a valid amount")
elif amount > balance:
    print("❌ Insufficient balance")
elif amount % 100 != 0:
    print("❌ Amount should be a multiple of 100")
else:
    balance -= amount
    print(f"✅ Withdrawal successful! Amount: {amount}")
    print(f"💰 Remaining balance: {balance}")
