"""
l = [ i for i in range(50)  ]   # create a list of lements from 0 to 9

print(*l)


print(l[4:])  # print all elements from index 4 to end
print(l[:4])  # print all elements from index 0 to 4-1
print(l[2:6])  # print all elements from index 2 to 6-1
print(l[-8:-4])  # print all elements from index -8 to (-4-1)

print(l[::2])  # print all elements in steps of 2
print(l[10::2])  # print all elements, from 10 to 49, in steps of 2
print(l[:25:3])  # print all elements from 0 to (25-1), in steps of 3
print(l[10:35:4])  # print all elements from 0 to (25-1), in steps of 3

evens = l[::2]
odds = l[1::2]
print(*evens)
print(*odds)
"""

price = 109.95
disc = 0.10
amnt = price - (price * disc)

l = [ price - (price * disc) for i in range(10)  ]
print(*l)