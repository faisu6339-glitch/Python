lst=['Faisal','Aaliya', 'Shadmani','Ummehani','Sahani','Kulsum','Shaziya','Zainab','Talat']
print(lst)

#Access the Elements
print(lst[1])
print(lst[-1])


#Modify the values
print(lst)
lst[0]='Aaliya'
print(lst)

#2. Using list() Constructor
a = list((1, 2, 3, 'apple', 4.5))  
print(a)

b = list("GFG")
print(b)

#3.ist append() Method

#Ex-1
z=[2,5,8]
z.appeeend(9)
print(z)

#Ex-2
x=[1,21,8,7]

x.append([5,21,69])
print(x)

#Ex-3
y=[]
for i in range(5):
    y.append(i)
print(y)

#4 extend:
p=[1,2,3,4,5]
p.append([8,9])
print(p)

q=[3,2,1,6]
q.extend([5,7])
print(q)

#5.Removing Elements from List
t=[8,5,2,1,3]
t.remove(3)
print("After remove(3):",t)

popped_val=t.pop(1)
print("After element:",popped_val)
print("After popped(1):",t)

del t[0]
print("After del[0]:",t)

#6. Iterating Over Lists
s=['a','b','d','o']
for i in s:
    print(i)


#7.Nested List
matrix = [ [1, 2, 3],
           [4, 5, 6],
           [7, 8, 9] ]
print(matrix[1][2])

# Slicing
Fruits=['apple','banana','grapes','pineapple','mango']
print(Fruits[1:3])

#Length of string
print(Fruits)
print(len(Fruits))

#Sorting
lst1=[9,85,2,44,56,5,6,3,2]
print(lst1)
print(sorted(lst1))

#Finding Element
lst2=['Faisal','Aaliya', 'Shadmani','Ummehani','Sahani','Kulsum','Shaziya','Zainab','Talat']
print(lst2.index('Aaliya'))

#Count
d=[7,7,7,8,8,9,5,6,8,3,4,2,4,5,69,8,5,,5,2,1,1]
print(d)
print(d.count(7))

#Maximum & Minimum

lst3=[4,88,5,95,63,1,2,55,8,7,5,65,98]
print(lst3)
print(min(lst3))
print(max(lst3))




#Iterating the elements of list
print(lst3)
for i in range(len(lts3)):
    print(i,lst3[i])


#Iterating the elements of list in reverse order
print(lst3)
for i in range(len(lts3)-1,-1,-1):
    print(i,lst3[i])
