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
List comprehension
[ expression for item in list ]
"""

"""
l=[]

#l = [i for i in range(10)]
for i in range(10):
    l.append (i)
print(l)
"""

# list of first 10 multiples of 2
"""
l = []
#for i in range(2, 21, 2):
for i in range(10):
    l.append( (i+1)*2 )
print(l)
"""

l = [ (i+1)*2 for i in range(10) ]
print(l)

l.insert(3, 100)
print(l)

l.insert(20, 100)
print(l)

l.insert(-3, 100)
print(l)


l.remove(100)  # search for the element and remove its 2st instance in the list
l.remove(100)
print(l)

l.pop()  # by default remove the last element from the list
print(l)

l.pop(5)  # remove the ellement at index 5 (6th element) from the list
print(l)
