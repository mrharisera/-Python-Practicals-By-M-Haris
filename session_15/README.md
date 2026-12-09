Session 15 — Files and Modules

Student Name: Muhammad Haris
Course: AI Engineering Diploma

1. Introduction

In this session, I learned how to create, write, read and append data in files. I also learned how to use Python's built-in modules.

2. File Modes

Mode| Description
r| Read a file
w| Write to a file
a| Append data to a file

3. Practical 1 — Writing Data to a File

with open("names.txt", "w") as f:
    f.write("Haris\n")
    f.write("Ali\n")
    f.write("Ahmed\n")

print("Names saved successfully.")

Output

Names saved successfully.

4. Practical 2 — Reading a File

with open("names.txt", "r") as f:
    content = f.read()

print(content)

Output

Haris
Ali
Ahmed

5. Practical 3 — Appending Data

with open("names.txt", "a") as f:
    f.write("Usman\n")
    f.write("Sara\n")

print("New names added.")

Output

New names added.

6. Practical 4 — Reading Line by Line

with open("names.txt", "r") as f:
    for line in f:
        print(line.strip())

Output

Haris
Ali
Ahmed
Usman
Sara

7. Practical 5 — Math Module

import math

print("Square root:", math.sqrt(16))
print("Value of pi:", math.pi)

Output

Square root: 4.0
Value of pi: 3.141592653589793

8. Practical 6 — Random Module

import random

names = ["Haris", "Ali", "Ahmed", "Usman"]

print("Random student:", random.choice(names))
print("Random number:", random.randint(1, 10))

Note

Random values may change every time the program runs.

9. Practical 7 — Square Root Using User Input

import math

number = float(input("Enter a number: "))

print("Square root:", math.sqrt(number))

Output

Enter a number: 25
Square root: 5.0

10. Error Handling Practice

Opening a file that does not exist in read mode causes a FileNotFoundError.

with open("missing_file.txt", "r") as f:
    print(f.read())

11. Important Notes

- "w" mode replaces existing file content.
- "a" mode preserves old content and adds new data.
- "\n" creates a new line.
- "math" provides mathematical functions.
- "random" generates random selections and numbers.
- Avoid naming your own files "math.py" or "random.py".

12. Session Assessment

Quiz Score: 5/5

Session 15 Completed Successfully.
