# Session 6: For Loops and range()

# Practical 1: Print numbers from 1 to 10
for i in range(1, 11):
    print(i)


# Practical 2: Print numbers from 0 to 4
for i in range(5):
    print(i)


# Practical 3: Add numbers from 1 to 100
total = 0

for i in range(1, 101):
    total += i

print("Total:", total)


# Practical 4: Multiplication Table
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# Practical 5: Even numbers from 2 to 20
for i in range(2, 21, 2):
    print(i)


# Practice: Choose between for and while
for day in range(1, 6):
    print("Day", day)
