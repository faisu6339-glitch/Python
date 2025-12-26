'''Update Method'''
ep1={111:35, 123:45, 231:76, 987:65, }
ep2={21:1, 31:8, 45:9}

ep1.update(ep2)
print(ep1)

'''remove value'''
ep1.pop(111)
print(ep1)

'''remove last value'''
ep1.popitem()
print(ep1)