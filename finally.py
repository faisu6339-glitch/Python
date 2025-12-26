'''try:
    l=[1,2,3,4]
    i=int(input("Enter the index:"))
    print(l[i])
except:
    ("some error occured")
finally:
    print("I am always executed")'''

#Using Function for finally keyword
    
def func1():
    try:
      l=[1,2,3,4]
      i=int(input("Enter the index:"))
      print(l[i])
      return 1
    except:
       print("some error occured")
       return 0
    finally:
        print("I am always executed")
x=func1()
print(x)

