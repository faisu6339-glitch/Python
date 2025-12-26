'''Manipulating Tuples'''
countries =("Span","England", "Italy", "India", "Germany")
temp=list(countries)
temp.append("Russia")   #add item
temp.pop(3)             #remove item
temp[2]="Finland"       #change item
countries=tuple(temp)
print(countries)

'''Concentate Tuples'''
countries1=("Pakistan","Afghanistan","Bangladesh","Sri Lanka")
countries2=("Vietnam","India","China")
southEastAsia=countries1+countries2
print(southEastAsia)

'''Methods in Tuples'''
tuple1=(0,1,2,3,3,3,4,5,6,6,6,6,7,7,8,9)
res=tuple1.count(6)
print('count of 6 in tuple is::',res)

tuple2=(0,1,2,3,3,3,4,5,6,6,6,6,7,7,8,9)
res=tuple2.index(6)
print('count of 6 in tuple is::',res)