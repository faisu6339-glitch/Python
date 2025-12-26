# Taking user input
a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)   # quotient only
print("Modulus:", a % b)           # remainder
print("Exponentiation:", a ** b)   # a^b
print("Negation of a:", -a)
print("Positive of b:", +b)
print("Absolute Value of -a:", abs(-a))


#Comparison (Relational) Operators
x = 5
y = 10

print("x == y:", x == y)
print("x != y:", x != y)
print("x > y:", x > y)
print("x < y:", x < y)
print("x >= y:", x >= y)
print("x <= y:", x <= y)

#3. Logical Operators
p = True
q = False

print("p and q:", p and q)
print("p or q:", p or q)
print("not p:", not p)
print("not q:", not q)

#4. Bitwise Operators
m = 6  # In binary: 110
n = 3  # In binary: 011
print("m & n (AND):", m & n)   # 2 (010 in binary)
print("m | n (OR):", m | n)    # 7 (111 in binary)
print("m ^ n (XOR):", m ^ n)   # 5 (101 in binary)
print("~m (NOT):", ~m)          # -7 (inverts bits)
print("m << 1 (Left Shift):", m << 1)  # 12 (1100 in binary)
print("m >> 1 (Right Shift):", m >> 1) # 3
print("n << 2 (Left Shift):", n << 2)  # 12 (1100 in binary)
print("n >> 1 (Right Shift):", n >> 1) # 1
print("n >> 2 (Right Shift):", n >> 2) # 0

#Assignment Operators
var = 10
print("Initial value:", var)
var += 5
print("After var += 5:", var)
var -= 3
print("After var -= 3:", var)
var *= 2
print("After var *= 2:", var)
var /= 4
print("After var /= 4:", var)
var //= 2
print("After var //= 2:", var)
var %= 3
print("After var %= 3:", var)
var **= 2
print("After var **= 2:", var)

#Membership Operators
x = 24
y = 20
list = [10, 20, 30, 40, 50]

if (x not in list):
    print("x is NOT present in given list")
else:
    print("x is present in given list")

if (y in list):
    print("y is present in given list")
else:
    print("y is NOT present in given list")