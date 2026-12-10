Session 20 – Algorithms: Lists as Arrays

Student Name: Muhammad Haris
Topic: Lists as Arrays
Programming Language: Python

Objective

To understand how lists work as arrays, why accessing an item by index is fast, and why inserting or deleting items at the beginning takes more work.

Concepts Learned

- Understanding lists as a row of indexed items.
- Accessing elements using indexes.
- Adding items using "append()".
- Inserting items using "insert()".
- Deleting items using "del".
- Understanding O(1) and O(n) time complexity.
- Comparing append and front insertion.
- Understanding why items need to move when inserting at the beginning.
- Using Python's "time" module to compare operation times.

Example Code

items = [10, 20, 30, 40, 50]

print("Original List:", items)

print("Access Item:", items[3])

items.append(60)
print("After Append:", items)

items.insert(0, 5)
print("After Insert:", items)

del items[0]
print("After Delete:", items)

Output

Original List: [10, 20, 30, 40, 50]
Access Item: 40
After Append: [10, 20, 30, 40, 50, 60]
After Insert: [5, 10, 20, 30, 40, 50, 60]
After Delete: [10, 20, 30, 40, 50, 60]

Time Complexity

List Operation| Time Complexity
Access "items[i]"| O(1)
"append(x)"| O(1)
"insert(0, x)"| O(n)
"del items[0]"| O(n)

Key Learning

Accessing an item by index is fast because Python can jump directly to that position. Inserting or deleting at the beginning requires other items to move, so the work grows with the list size.

Status: Session 20 – Learning Completed
