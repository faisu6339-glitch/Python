'''class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id

    def showDetails(self):
        print(f"The name of Employee:{self.name} is {self.id}")

e=Employee("Faisal Anwar",777)
e.showDetails()
e=Employee("Aaliya Fatma",786)
e.showDetails()'''

'''Inheritence'''
class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id

    def showDetails(self):
        print(f"The name of Employee:{self.name} is {self.id}")

class Programmer(Employee):
    def showLanguage(self):
        print("The default language is python")

e1=Employee("Faisal Anwar",777)
e1.showDetails()
e=Employee("Aaliya Fatma",786)
e.showDetails()
e2=Programmer("Aaliya",7255)
e2.showDetails()
e2.showLanguage()

