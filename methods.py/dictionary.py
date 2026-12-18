student = {
    "name": "Rahul",
    "age": 20,
    "marks": 85
}

print("Original:", student)
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("Name:", student.get("name"))

student.update({"age": 21})
print("Updated:", student)

student.setdefault("city", "Hyderabad")
print("After setdefault:", student)

print("Length:", len(student))

student.pop("marks")
print("After pop:", student)