class Employee:
    def __init__(self,name):
        self.name=name
    def show(self):
        print(f"The name is {self.name}")

class Dancer:
     def __init__(self,dance):
        self.dance=dance
     def show(self):
        print(f"The name is{self.name}")

class DancerEmployee(Employee,Dancer):
    def __init__(self,dance,name):
        self.dance=dance
        self.name=name

O=DancerEmployee("FAISAL SHEIKH","HIP-HOP")
print(O.name)
print(O.dance)
O.show()