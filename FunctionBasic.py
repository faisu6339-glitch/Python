def greet():
    print("Aaliya Fatma")
greet()
for i in range(5):
     greet()

#GCD & LCM
import math
def gcd_lcm(x, y):
    gcd = math.gcd(x, y)
    lcm = (x * y) // gcd
    return gcd, lcm
print(gcd_lcm(12, 15))  # Output: (3, 60)

#Text Word Frequency Counter
from collections import Counter
def word_frequency(text):
    words = text.split()
    frequency = Counter(words)
    return frequency
text = "hello world hello"
print(word_frequency(text))  # Output: Counter({'hello': 2, 'world': 1})

#Global & Local Variables
g_var=10  # Global variable
def scope():
    l_var=5  # Local variable
    print(g_var,l_var)
#print(g_var,l_var)  # This will raise an error
scope() 

n=(input("Enter a number: "))
def func(n):
    print('Hello',n)
func(n)
func('hello')


#sum of two numbers
def add(a,b):
    return a+b
print(add(3,5))
print(add(10,20))
print(add(-3,5))

#Passing parameters with print
def sumb (a=0,b=0):
    print(a,b,a+b)
subm(3,5)
subm(a=10,b=20)