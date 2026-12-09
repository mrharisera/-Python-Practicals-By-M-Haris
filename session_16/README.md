Session 16 — Algorithms: Fast and Slow

Student Name: Muhammad Haris
Course: AI Engineering Diploma

1. Introduction

In this session, I learned about algorithm efficiency and how to compare fast and slow operations in Python.

2. Time Complexity

- O(1) — Constant Time: The operation takes approximately the same amount of work regardless of input size.
- O(n) — Linear Time: The amount of work increases as the number of items increases.

3. Practical 1 — List Indexing and Looping

numbers = [10, 20, 30, 40, 50]

print("Third item:", numbers[2])

for number in numbers:
    print(number)

Output

Third item: 30
10
20
30
40
50

4. Practical 2 — List Operations

numbers = [10, 20, 30]

print("Index access:", numbers[1])

numbers.append(40)
print("After append:", numbers)

numbers.insert(0, 5)
print("After insert:", numbers)

Output

Index access: 20
After append: [10, 20, 30, 40]
After insert: [5, 10, 20, 30, 40]

5. Practical 3 — Comparing Operation Time

import time

size = 10000

items = []

start = time.time()

for i in range(size):
    items.append(i)

append_time = time.time() - start

items = []

start = time.time()

for i in range(size):
    items.insert(0, i)

insert_time = time.time() - start

print("Append time:", append_time)
print("Insert time:", insert_time)

Sample Output

Append time: Depends on device
Insert time: Depends on device

Note: Actual timings vary depending on the device and execution conditions. Inserting at the beginning is generally slower for large lists.

6. Practical 4 — Counting Loop Steps

numbers = [10, 20, 30, 40, 50]

steps = 0

for number in numbers:
    steps += 1

print("Total steps:", steps)

Output

Total steps: 5

7. Time Complexity of List Operations

Operation| Time Complexity
List indexing| O(1)
append()| Average O(1)
insert(0, value)| O(n)
Loop through list| O(n)

8. Important Notes

- O(1) means constant-time growth.
- O(n) means linear growth.
- "append()" has average/amortized O(1) complexity.
- Inserting at the beginning shifts existing list elements.

9. Session Assessment

Quiz Score: 5/5

Session 16 Completed Successfully.
