"""
matrix or 2d list
"""

m1 = [
    [1, 2, 3],
    [2, 3, 4],
    [3, 4, 5],
    [4, 5, 6]
]

for r in m1:
    for e in r:
        print(e, end = " ")
    print ()

m2 = [
    [10, 20, 30],
    [20, 30, 40],
    [30, 40, 50],
    [40, 50, 60]
]

for r in m2:
    print(*r)

m3 = [
    #[ 0 for j in range(3)] for i in range(4)
    #[ 0 for j in range(len(m1[0]))] for i in range(len(m1))
    [ m1[i][j]+m2[i][j] for j in range(len(m1[0]))] for i in range(len(m1))
]

for r in m3:
    print(*r)

"""
for i in range(len(m1)):
    for j in range(len(m1[i])):
        m3[i][j] = m1[i][j] + m2[i][j]

for r in m3:
    print(*r)
"""