
# Session 03 - Comparisons and if/else
# Student: Muhammad Haris

# Task 1: Pass or Fail Checker
print("=== Pass or Fail Checker ===")

marks = int(input("Enter your marks: "))

if marks >= 50:
    print("Pass")
else:
    print("Fail")


# Task 2: Voting Age Checker
print("\n=== Age Checker ===")

age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote.")
else:
    print("You are too young to vote.")


# Task 3: Password Checker
print("\n=== Password Checker ===")

password = input("Enter the password: ")

if password == "python123":
    print("Correct")
else:
    print("Wrong")


# Task 4: Even or Odd Checker
print("\n=== Even or Odd Checker ===")

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# Task 5: Compare Two Numbers
print("\n=== Number Comparison ===")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print("First number is bigger.")
elif num2 > num1:
    print("Second number is bigger.")
else:
    print("Both numbers are equal.")
  
