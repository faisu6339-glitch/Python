salary = int(input("Enter your Salary: "))
age = int(input("Enter your Age: "))
credit_score = int(input("Enter your Credit Score: "))

if salary >= 30000 and age >= 21 and credit_score >= 650:
    print("Eligible for Loan")
elif salary >= 50000 and age >= 18:
    print("Eligible for Loan with lower credit score")
elif age > 60 and credit_score >= 700:
    print("Eligible for Senior Citizen Loan")
else:
    print("Not Eligible for Loan")
