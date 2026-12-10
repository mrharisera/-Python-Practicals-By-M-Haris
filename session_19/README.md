Session 19 – Python: NumPy Basics

Student Name: Muhammad Haris
Topic: NumPy Basics
Programming Language: Python

Objective

To learn how to install and use NumPy, create arrays, and perform mathematical operations on multiple numbers at once.

Concepts Learned

- What NumPy is and why it is used.
- Installing and importing NumPy.
- Creating NumPy arrays using "np.array()".
- Understanding array shape and dimensions.
- Performing mathematical operations on arrays.
- Using NumPy functions such as:
  - "sum()"
  - "mean()"
  - "max()"
  - "min()"
- Understanding the difference between Python lists and NumPy arrays.
- Working with 2D arrays.

Installation

pip install numpy

Example Code

import numpy as np

marks = np.array([82, 74, 91, 68, 77])

print("Marks:", marks)
print("Shape:", marks.shape)
print("Total:", marks.sum())
print("Average:", marks.mean())
print("Highest:", marks.max())
print("Lowest:", marks.min())

print("After Grace Marks:", marks + 5)

Output

Marks: [82 74 91 68 77]
Shape: (5,)
Total: 392
Average: 78.4
Highest: 91
Lowest: 68
After Grace Marks: [87 79 96 73 82]

Key Learning

NumPy makes mathematical operations on arrays easier and allows calculations on multiple elements without writing a loop.

Status: Session 19 – Learning Completed
