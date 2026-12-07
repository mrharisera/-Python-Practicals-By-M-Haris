# Session 11: Dictionaries
# Student: Muhammad Haris

student = {"name": "Ayesha", "age": 17, "marks": 82}
print(student)

print(student["name"])
print(student["marks"])

student["city"] = "Karachi"
student["marks"] = 85
print(student)

print(student.get("phone", "not given"))
print("city" in student)
print(len(student))

del student["age"]
print(student)

for key, value in student.items():
    print(key, ":", value)

students = [
    {"name": "Ayesha", "marks": 82},
    {"name": "Bilal", "marks": 74},
    {"name": "Sana", "marks": 91}
]

for item in students:
    print(item["name"], "scored", item["marks"])

my_student = {
    "name": "Muhammad Haris",
    "age": 17,
    "city": "Karachi"
}
print(my_student)

for key, value in my_student.items():
    print(key, ":", value)
