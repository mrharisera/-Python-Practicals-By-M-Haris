# Session 7: Loop Practice

# Task 1: Guess the Number
secret = 7
guess = 0
attempts = 0

while guess != secret:
    guess = int(input("Guess the number: "))
    attempts += 1

    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct!")

print("You took", attempts, "attempts")


# Task 2: Sum and Average of Five Marks
total = 0

for i in range(1, 6):
    mark = float(input("Enter mark " + str(i) + ": "))
    total += mark

average = total / 5

print("Sum:", total)
print("Average:", average)


# Task 3: Star Triangle
for i in range(1, 6):
    print("*" * i)


# Task 4: Upside Down Star Triangle
for i in range(5, 0, -1):
    print("*" * i)


# Practice: Even Numbers and Their Total
total = 0

for number in range(2, 21, 2):
    print(number)
    total += number

print("Even Numbers Total:", total)

if attempts > 5:
    print("Try to be faster next time.")
