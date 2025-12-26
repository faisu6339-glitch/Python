x = 4
match x:
    case 0:
        print("x is a Zero")
    case 4 if x % 2 == 0:
        print("x % 2 == 0 and case is 4")
    #case_if x < 10:
     #   print("x is < 10")
    case_:
        print(x)
