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
l = [1, 2.5, 'ABC', True, ['Red', 'Green', 'Blue']]
#print(l)

# indexed access - read/write operations, slicing, jumping, reversing
for i in range(len(l)):   # for each index i in the range 0 to (len-1), do this to l[i]
    print(f"{i}: {l[i]}")
    #l[i] = (i+10)*4
#print(l)

print(f"{'-'*20}")

# enumerator loop - read-only access, and no other juggling is possible
for e in l:  # for each element e in the list l, do this using e
    print(e)
    #e = 'Test'
#print(l)

print(f"{'-'*20}")
for e in l:
    if isinstance(e, bool): print("boolean: ", e)
    elif isinstance(e, int): print("integer: ", e)
    elif isinstance(e, float): print("floating point number: ", e)
    elif isinstance(e, str): print("string: ", e)
    elif isinstance(e, list):
        for se in e:
            print(se, end = ", ")
    