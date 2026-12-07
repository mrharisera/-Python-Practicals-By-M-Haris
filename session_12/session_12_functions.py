# Session 12: Functions
# Student: Muhammad Haris

def greet(name):
    print("Hello,", name)

greet("Ayesha")
greet("Bilal")


def add(a, b):
    return a + b

result = add(3, 4)
print(result)
print(add(10, 5) * 2)


def check_marks(marks):
    if marks >= 50:
        return "Pass"
    else:
        return "Fail"

print(check_marks(75))
print(check_marks(35))


def welcome(name):
    print("Welcome to Python,", name)

welcome("Haris")
welcome("Ali")
welcome("Sara")
