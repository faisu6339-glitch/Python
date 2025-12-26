'''List Examples'''
marks=[3, 5, 6,"faisal",True,2 ,7, 8]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])

'''Negative Indexing'''
print(marks[-3])
print(marks[len(marks)-3])
print(marks[5-3])
print(marks[2])

'''Searching Elements in List'''
if "faisal" in marks:
    print("Yes")
else:
    print("No")

if "ais" in "faisal":
        print("Yes")

'''Print all marks in one line'''
print(marks)
print(marks[:])
print(marks[:1])
print(marks[1:])
print(marks[1:-1])
print(marks[1:4])
print(marks[1:4:2])
print(marks[1:8:3])

'''List Comprehension'''
lst1=[i for i in range(4)]
print(lst1)
lst2=[i*i for i in range(4)]
print(lst2)
lst3=[i*i for i in range(15) if i%2==0]
print(lst3)