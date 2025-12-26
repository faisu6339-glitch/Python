'''Dictionary'''
'''dic ={
    "faisal":"Akru",
    "Aaliya":"Sincere"
}
print(dic["faisal"])'''

'''Employe-ID'''
'''dic={
    111:"faisal",
    123:"Aaliya",
    321:"Ekram",
    987:"Salahuddin"
}
print(dic[123])'''

'''Information'''
info={'name':'faisal','age':18,'eligible':True}
print(info)
print(info['name'])
print(info.get('eligible'))

'''KEYS'''
info={'name':'faisal','age':18,'eligible':True}
print(info)
print(info.keys())
print(info.values())

for key in info.keys():
    print(info[key])

'''Using f'''
for key in info.keys():
    print(f"The value corresponding to the key {key} is {info[key]}")

'''using items'''
print(info.items())
for key, value in info.items():
     print(f"The value corresponding to the key {key} is {value}")





