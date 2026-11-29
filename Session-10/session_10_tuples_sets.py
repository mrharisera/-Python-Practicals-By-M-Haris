# Session 10: Tuples and Sets

# Practical 1: Remove Duplicate Numbers
numbers = [4, 7, 4, 2, 7, 9, 2]

unique = set(numbers)

print("Unique Numbers:", sorted(unique))


# Practical 2: Store Coordinates in a Tuple
point = (24.86, 67.01)

print("Latitude:", point[0])
print("Longitude:", point[1])
print("Total Values:", len(point))


# Practical 3: One-Item Tuple
single_item = (5,)

print("Single Item Tuple:", single_item)
print("Type:", type(single_item))


# Practical 4: Count Different Names
names = ["Ali", "Bilal", "Ali", "Haris", "Bilal", "Sana"]

unique_names = set(names)

print("Unique Names:", unique_names)
print("Different Names:", len(unique_names))


# Practical 5: Enter Five Numbers
numbers = set()

for i in range(5):
    number = int(input("Enter a number: "))
    numbers.add(number)

print("Unique Numbers:", sorted(numbers))
print("Different Numbers:", len(numbers))


# Practice at Home: Print Each Name Once
names = ["Ali", "Haris", "Sana", "Ali", "Bilal", "Haris"]

unique_names = set(names)

print("Names Without Repetition:")

for name in sorted(unique_names):
    print(name)
