
# Session 02 - Type Conversion and Arithmetic
# Student: Muhammad Haris

# Task 1: Two-Number Calculator
print("=== Two Number Calculator ===")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division is not possible by zero.")

# Task 2: Minutes to Hours and Minutes
print("\n=== Minutes to Hours ===")

total = int(input("Enter total minutes: "))

hours = total // 60
minutes = total % 60

print(hours, "hours and", minutes, "minutes")

# Task 3: Square of a Number
print("\n=== Square Calculator ===")

number = int(input("Enter a number: "))

print("Square:", number ** 2)

# Task 4: Seconds to Hours, Minutes and Seconds
print("\n=== Seconds Converter ===")

total_seconds = int(input("Enter total seconds: "))

hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600

minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

print(hours, "hours,", minutes, "minutes and", seconds, "seconds")

# Task 5: Text and Number Conversion
print("\n=== Type Conversion ===")

age = 17

print("Age:", age)
print("Age: " + str(age))

# Text Addition Example
print("5" + "3")
