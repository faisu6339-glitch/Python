#1. Integers, Floats, Strings
x = 10          # int
y = 3.14        # float
name = "Aaliya Fatma"  # string

print("Integer:", x)
print("Float:", y)
print("String:", name)

#Boolean Type
is_active = True  # boolean
is_admin = False # boolean
print("Is Active:", is_active)
print("Is Admin:", is_admin)
print("Type of is_active:", type(is_active))
print("Type of is_admin:", type(is_admin))

#Type Checking
print("Type of x:", type(x))
print("Type of y:", type(y))
print("Type of name:", type(name))
print("Type of 42:", type(42))
print("Type of 3.14:", type(3.14))

#4. List (Mutable Sequence)
cars = ["BMW", "Audi", "Mercedes"]
print("Cars List:", cars)
print("First Car:", cars[0])
cars.append("Toyota")
print("Updated Cars List:", cars)
cars[1] = "Honda"
print("Modified Cars List:", cars)
cars.remove("BMW")
print("After Removal Cars List:", cars)

#5. Tuple (Immutable Sequence)
coordinates = (10.0, 20.0)
print("Coordinates Tuple:", coordinates)
print("First Coordinate:", coordinates[0])
# coordinates[0] = 15.0  # This will raise an error since tuples are immutable  
print("Type of coordinates:", type(coordinates))
print("Length of coordinates:", len(coordinates))
print("Index of 20.0 in coordinates:", coordinates.index(20.0))
print("Count of 10.0 in coordinates:", coordinates.count(10.0))
print("Sliced Coordinates (0:1):", coordinates[0:1])
print("Sliced Coordinates (1:):", coordinates[1:])
print("Sliced Coordinates (:1):", coordinates[:1])
print("Sliced Coordinates (:):", coordinates[:])

colors = ("red", "green", "blue")
print("Tuple:", colors)
print("First Color:", colors[0])
print("Type of colors:", type(colors))
print("Length of colors:", len(colors))

student = {"name": "Aaliya Fatma", "age": 21, "marks": 88}
student["age"] = 22  # update value
print("Dictionary:", student)
print("Name:", student["name"])
print("Age:", student["age"])
student["grade"] = "A"  # add new key-value pair
print("Updated Dictionary:", student)
print("Type of student:", type(student))
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("Get age using get():", student.get("age"))

#6. Nested Data Structures
students = [
    {"name": "Aaliya Fatma", "marks": [85, 90, 78]},
    {"name": "Shadmani Noor", "marks": [70, 88, 92]}
]

for s in students:
    avg = sum(s["marks"]) / len(s["marks"])
    print(s["name"], "Average Marks:", avg)

