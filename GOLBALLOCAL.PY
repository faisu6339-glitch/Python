'''Before TELA-BELA'''


x=4  
print(x)

def hello():
    x=5

    print(x)
    print("HELLO FAISAL")
hello()

'''After TELA-BELA'''


x=4  
print(x)

def hello():
    x=5
    print(f"The local x is {x}")
    print("HELLO FAISAL")

print(f"The global x is {x}")
hello()
print(f"The global x is {x}")


'''Local AND Global Variables Difference'''

x=10 #global variable

def my_function():
    y=7 #local variable
    print(y)

my_function()
print(x)
print(y)   #This will cause an error because y is alocal variable and is not accessed
             #outside of the my_function

'''Accesing Local Variable'''


x=10 #global variable

def my_function():
    global x
    x=9
    y=7 #local variable
    print(y)

my_function()
print(x)