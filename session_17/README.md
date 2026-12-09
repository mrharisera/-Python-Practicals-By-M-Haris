Session 17 — Classes and Objects

Student Name: Muhammad Haris
Course: AI Engineering Diploma

1. Introduction

In this session, I learned about Python classes and objects, constructors, attributes, methods and how to update object values.

2. Important Definitions

- Class: A blueprint for creating objects.
- Object: An instance of a class.
- Attribute: A variable that stores object data.
- Method: A function defined inside a class.
- self: Refers to the current object.
- init(): A special method that initializes an object.

3. Practical 1 — Creating a Class

class Student:
    name = "Haris"
    age = 22

student1 = Student()

print("Name:", student1.name)
print("Age:", student1.age)

Output

Name: Haris
Age: 22

4. Practical 2 — Creating Multiple Objects

class Student:
    pass

student1 = Student()
student2 = Student()
student3 = Student()

student1.name = "Haris"
student2.name = "Ali"
student3.name = "Ahmed"

print(student1.name)
print(student2.name)
print(student3.name)

Output

Haris
Ali
Ahmed

5. Practical 3 — Using Constructor

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Haris", 22)
student2 = Student("Ali", 20)

print("Student 1:", student1.name, student1.age)
print("Student 2:", student2.name, student2.age)

Output

Student 1: Haris 22
Student 2: Ali 20

6. Practical 4 — Creating a Method

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("My name is", self.name)
        print("My age is", self.age)

student1 = Student("Haris", 22)
student1.introduce()

Output

My name is Haris
My age is 22

7. Practical 5 — Displaying Student Details

class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def show_details(self):
        print("Student Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)

student1 = Student("Haris", 22, "AI Engineering")
student1.show_details()

Output

Student Details
Name: Haris
Age: 22
Course: AI Engineering

8. Practical 6 — Taking User Input

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)

name = input("Enter student name: ")
age = int(input("Enter student age: "))

student1 = Student(name, age)
student1.show_details()

Sample Output

Enter student name: Haris
Enter student age: 22
Name: Haris
Age: 22

9. Practical 7 — Updating Object Attributes

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Haris", 22)

print("Before Update:")
print(student1.name)
print(student1.age)

student1.age = 23

print("After Update:")
print(student1.name)
print(student1.age)

Output

Before Update:
Haris
22
After Update:
Haris
23

10. Important Notes

- A class can create multiple objects.
- Every object can have its own attributes.
- The constructor initializes object data.
- Methods define the actions an object can perform.
- The "self" keyword refers to the current object.

11. Session Assessment

Quiz Score: 5/5

Session 17 Completed Successfully.
