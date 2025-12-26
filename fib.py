n=int(input("Enter the numbers"))
first=0  #variable 1
second=1  #variable 2
for i in range(n):
    print(first)
    temp=first    #temp is a variable
    first=second
    second=temp+second
          
      
