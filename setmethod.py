s1={1,2,4,5,6}
s2={1,5,7,8,9,2,1}
print(s1.union(s2))

print(s1,s2)
s1.update(s2)

#SET:: INTERSECTION & UNION
cities={"TOKYYO", "MADRID", "BERLIN", "DELHI"}
cities2={"TOKYYO", "SEOUL", "BERLIN", "KABUL"}
cities3=cities.union(cities2)
print(cities3)
cities3=cities.intersection(cities2)
print(cities3)

#SET:: SYMMETRIC DIFFERENCE & DIFFERENCE
cities={"TOKYYO", "MADRID", "BERLIN", "DELHI"}
cities2={"TOKYYO", "SEOUL", "BERLIN", "KABUL"}
cities3=cities.symmetric_difference(cities2)
print(cities3)


cities={"TOKYYO", "MADRID", "BERLIN", "DELHI"}
cities2={"TOKYYO", "SEOUL", "BERLIN", "KABUL"}
cities3=cities.difference(cities2)
print(cities3)
