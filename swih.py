def xyz(x):
    switcher={
        0:"zero",
        1:"one",
        2:"two",
        3:"three",
        }
        return switcher.get(x,"Option not available")
 
 n=int(input("Enter your choicee"))
 c=xyz(n)
 print(c)