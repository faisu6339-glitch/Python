units=int(input("Enter the number of units consumed: "))
if units<=100:
    bill=units*4.5
elif units<=200:
    bill=100*4.5+(units-100)*6
elif units<=300:
    bill=100*4.5+100*6+(units-200)*10
else:
    bill=100*4.5+100*6+100*10+(units-300)*20
print("The total electricity bill is: Rs.",bill)# Electricity Bill Calculator