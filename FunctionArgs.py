'''def average(a,b):
    print("The average is",(a+b)/2)
average(4,6)'''

'''Arguments Passing'''
def average(a=4,b=6):
    print("The average is",(a+b)/2)
average()

'''Default Arguments'''
def average(a=4,b=6):
    print("The average is",(a+b)/2)
average(1,2)