class person:
    def __init__(self, n, o):
        self.name=n
        self.occ=o
    def info(self):
        print(f"{self.name} is a {self.occ}")

a=person("faisal","Developer")
b=person("aaliya","doctor")
a.info()
b.info()
