l=[1,21,14,16,7,8,1,1,19]
print(l)
l.append(7)
print(l)
l.sort()
print(l)
l.sort(reverse=True)
print(l)
l.reverse()
print(l)
print(l.index(14))
print(l.count(1))

m=l.copy()
m[0]=0
print(l)

l.insert(1,999)
print(l)

m=[900,800,700]
l.extend(m)
print(l)

'''concatenating Two List'''
n=[100,200,3000,400]
o=l+n
print(o)