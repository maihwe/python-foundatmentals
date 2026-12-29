"""
Lists that maintain similar items or entities: shopping list, a to-do list, a list of students, a list of products in my cart,
list of discounted products as clearance sale, so on.

List operations: creating an empty list, adding items one after the other, inserting new item in-between, searching an removing
an item, remove the items from teh top/tail of the list, count of a specific element, reverse a list, find the minimum or the
maximum elements, so on.

[1, 2, 3, 4]
["A", "C", "D"]
['NYC', 'MC', 'WDC', 'Lagos', 'ND']

Lists in progamming langauges are stored as arrays, and can also be multi-dimentsional list, typically knows ans matrix
[1, 2, 3]
[2, 3, 4]
[4, 5, 6]
"""
"""
() - parenthesis - tuples
{} - braces - dictionary and sets
[] - brackets - lists; and dictionary and tuples for element access
"""


"""
 l - [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
 i - [ 0,  1,  2,  3,  4,  5,  6,  7,  8,   9]  --> +ve index, 0 to len-1
 i - [-10,-9, -8, -7, -6, -5, -4, -3, -2,  -1]  --> -ve index, -1 to -len
"""

l = []  # empty list
"""
print(l, len(l))
l.append(10)
print(l, len(l))
"""
for i in range (1, 20, 3):
    l.append(i)

#print(len(l), "list: ", l)
for i in range(len(l)):
    print(f"l[{i}]: {l[i]}", end = " | ")

print()
for i in range(-1, -(len(l)+1), -1):
    print(f"l[{i}]: {l[i]}", end = " | ")


