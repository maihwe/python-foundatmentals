l = [10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]
# --[ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10]  normal or +ve index 
# --[-11, -10, -9,-8,-7, -6, -5, -4, -3, -2, -1]  reverse or -ve index 

print(l)
"""
print(l[1])  #  the 2nd element on the list as the index start at 0 
print(l[0])  #  the 1st element on the list as the index start at 0 
print(l[len(l)-1])  #  the last element (len-1) on the list
print(l[-1])  #  the last element on the list, as -ve index works in reverse order
print(l[-6])
print(l[1:4])  # print elements at index 1, 2, 3 (not 4)
"""

print(l[5:])  # all elements from index 5 onward will get printed
print(l[:5])  # all elements up to index 5 (not including 5) will get printed
print(l[:-6])
print(l[-6:])
print(l[0:10:2])
print(l[0:len(l):2])
print(l[::3])

l2 = l[::3]
print(l2)

l2.insert(-10, 100)
print(l2)

l.reverse()
print(l)

l.insert(5, 26)
l.insert(9, 26)
print(l)
l.remove(26)
print(l)
l.pop()
print(l)
l.pop(4)
print(l)