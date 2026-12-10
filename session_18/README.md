Session 18 – Algorithms: Linear Search

Student Name: Muhammad Haris
Topic: Linear Search
Programming Language: Python

Objective

To understand how Linear Search checks list items one by one, finds a target value, returns its position, and counts comparisons.

Concepts Learned

- Searching items one by one.
- Using "range()" and "len()" to access list indexes.
- Returning the position of a found item.
- Returning "-1" when the target is not found.
- Counting the number of comparisons.
- Understanding best, average, and worst cases.
- Understanding the time complexity of Linear Search: O(n).

Practical Work

1. Created a "linear_search()" function.
2. Tested first, middle, last, and missing elements.
3. Created a "linear_search_count()" function.
4. Counted comparisons during searching.
5. Tested duplicate values in a list.
6. Practised searching marks entered by the user.
7. Learned why "return -1" must be outside the loop.

Example Code

def linear_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1

marks = [40, 55, 72, 68, 91]

print(linear_search(marks, 72))
print(linear_search(marks, 91))
print(linear_search(marks, 100))

Output

2
4
-1

Key Learning

Linear Search checks elements one by one. In the worst case, it checks every item, making its time complexity O(n).

Status: Session 18 – Learning Completed
