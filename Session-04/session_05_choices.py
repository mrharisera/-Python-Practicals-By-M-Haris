# Session 4: elif and Logical Operators

# Practical 1: Grade Calculator
marks = int(input("Enter your marks: "))

if marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


# Practical 2: Ticket Price
age = int(input("Enter your age: "))

if age < 5:
    print("Free")
elif age < 18:
    print("Child ticket: Rs 200")
elif age < 60:
    print("Adult ticket: Rs 500")
else:
    print("Senior ticket: Rs 300")


# Practical 3: Login using AND
username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "1234":
    print("Welcome")
else:
    print("Wrong username or password")


# Practical 4: Login using OR
username = input("Username: ")

if username == "admin" or username == "haris":
    print("Username accepted")
else:
    print("Wrong username")


# Practice at Home: Positive, Negative or Zero
number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")
