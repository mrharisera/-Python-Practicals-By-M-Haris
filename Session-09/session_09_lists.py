# Session 9: Lists

# Practical 1: Friends List
friends = ["Ayesha", "Bilal", "Sana", "Ali", "Usman"]

print("First Friend:", friends[0])
print("Last Friend:", friends[-1])
print("Total Friends:", len(friends))


# Practical 2: Shopping List
items = []

for i in range(5):
    item = input("Enter a shopping item: ")
    items.append(item)

print("Your Shopping List:")

for i in range(len(items)):
    print(i + 1, items[i])


# Practical 3: Find Largest Mark
marks = [82, 74, 91, 68, 77]

largest = marks[0]

for mark in marks:
    if mark > largest:
        largest = mark

print("Largest Mark:", largest)
print("Using max():", max(marks))


# Practical 4: Add, Remove and Sort
names = ["Ali", "Bilal", "Sana"]

names.append("Haris")
print("After Adding:", names)

names.remove("Bilal")
print("After Removing:", names)

numbers = [50, 20, 40, 10, 30]
numbers.sort()

print("Sorted Numbers:", numbers)


# Practical 5: Total and Average
marks = [80, 70, 90, 85, 75]

total = sum(marks)
average = total / len(marks)

print("Total:", total)
print("Average:", average)


# Practice at Home: Alphabetical Friends List
friends = ["Zain", "Ali", "Haris", "Bilal", "Sana"]

print("First Friend:", friends[0])
print("Last Friend:", friends[-1])
print("Total Friends:", len(friends))

friends.sort()

print("Alphabetical List:", friends)
