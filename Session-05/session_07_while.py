# Session 5: While Loops

# Practical 1: Count from 1 to 10
count = 1

while count <= 10:
    print(count)
    count += 1

print("Counting Complete")


# Practical 2: Password Loop
password = input("Enter the password: ")

while password != "python123":
    print("Wrong, try again.")
    password = input("Enter the password: ")

print("Correct")


# Practical 3: Running Total
total = 0
number = int(input("Enter a number (0 to stop): "))

while number != 0:
    total += number
    number = int(input("Enter a number (0 to stop): "))

print("Total:", total)


# Practical 4: Count from 10 down to 1
count = 10

while count >= 1:
    print(count)
    count -= 1


# Practice at Home: Table of 5
count = 1

while count <= 10:
    print("5 x", count, "=", 5 * count)
    count += 1
