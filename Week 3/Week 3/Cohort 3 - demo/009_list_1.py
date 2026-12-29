"""
Lists are used daily life and at work: shopping list, task lists, list of students, list of
high value custoemrs, list of custoemr who ahve not made any purchase in the alst few weeks, so on.

List operations - create, add items, add items at the end of the list - append, within a list - insert, 
remove an ite because you have done the specific task, length, reverse (sort order), slice the list, 
search or enumerate list (giving a special discount to all high-value customers)
"""

"""
() - parenthesis - functions, tuples
[] - brackets - list, to access elements in a dictionary
{} - braces - dictionary and sets
"""

l = []  # empty list 
print(l, len(l))

l.append(10)  # add the lement at the end of the list
l.append(10.55)
l.append("new york")
l.append(True)
l.append([10, 20, 30])
print(len(l), ": ", l)

"""
Accessing list elements vi index
l  = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]  # list has 10 elements
i  = [ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9]  # index always start at 0, 0 to len-1
-i = [-10,-9, -8, -7, -6, -5, -4, -3, -2,  -1]  # -ve index, -1 to -len
"""

print(l[0])  # element at index 0, or 1st element
print(l[3])  # element at index 3, or 4th element
print(l[4])  # element at index 4, or 5th element

"""
for i in range(len(l)):  # index based list acces, read/write acces
    print(f"{i}: {l[i]}")
"""

"""
Enumerate the list

for item in l:
    do-this-on-item
"""

for ele in l:  # it is always a read-only access of the element
    print(ele, end = " ")
    ele = "Test"
    print(ele)

print(l)

for i in range(len(l)):  # index based list acces, read/write acces
    print(f"{i}: {l[i]}")
    l[i] = "Test"

print(l)


l[0] = "Python"
l[1] = "programming"
l[2] = 3.14
print(l)

l.insert(3, "VS Code")
print(len(l), l)

"""
insert(5, 2000)
it will insert the value 2000 at index 5 and will push all elements toward right, and
increase the list length by 1
l  = [10, 20, 30, 40, 50, 2000, 60, 70, 80, 90, 100]  # list has 11 elements
i  = [ 0,  1,  2,  3,  4,    5,    6,  7,  8,  9, 10]  # index always start at 0, 0 to len-1
-i = [-11, -10,-9, -8, -7,  -6, -5, -4, -3, -2,  -1]  # -ve index, -1 to -len

insert(-20, 1000)
l  = [1000, 10, 20, 30, 40, 50, 2000, 60, 70, 80, 90, 100]
i  = [ 0,    1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11]

insert(20, 1000)
l  = [1000, 10, 20, 30, 40, 50, 2000, 60, 70, 80, 90, 100, 1000]
i  = [ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12]

"""
l.insert(-15, 100)
l.insert(10, 100)
print(len(l), l)