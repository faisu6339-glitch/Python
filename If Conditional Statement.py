#1. Odd or Even
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")
#2. Positive, Negative, or Zero
num1 = float(input("Enter a number: "))
if num1 > 0:
    print("Positive")
elif num1 < 0:
    print("Negative")
else:
    print("Zero")

#. Grade System
marks = int(input("Enter marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 40:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)
