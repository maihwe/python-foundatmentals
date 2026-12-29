"""
nested list - list within a list - matrix
"""
"""
l1 = [ i for i in range(1, 20, 3) ]
l2 = [ i for i in range(1, 20, 5) ]
l3 = [ i for i in range(1, 20, 7) ]

l = [l1, l2, l3]     # l is a nested list

for r in l:
    for ele in r:
        print(ele, end = " ")
    print()


for r in l:
    print(*r)
"""


m1 = [
    [ i*j for j in range(1, 6)]
    for i in range(1, 5)
]

m2 = [
    [ i+j for j in range(1, 6)]
    for i in range(1, 5)
]


mat = [
    [ m1[i][j]+m2[i][j] for j in range(5)]
    for i in range(4)
]
for r in mat:
    print(*r)