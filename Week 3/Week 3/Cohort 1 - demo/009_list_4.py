"""
Multi-dimensioanl lists - matrix if 2D
"""

m = [
    [1, 2, 3, 4],
    [2, 3, 4, 5],
    [4, 5, 6, 7],
    [9, 8, 7, 6],
    [7, 6, 5, 4]
]

# print (m)

#for r in m:
#    print(r)
"""
for r in m:
    for e in r:
        print(e, end=" ")
    print()

for r in m:
    for e in r:
        print (*r)
"""

m1 = [
    [1,2,3],
    [2,3,4]
]
m2 = [
    [1,2,3],
    [2,3,4]
]

m3 = [[0 for j in range(len(m1[i]))] for i in range(len(m1))]
# l = [do-this for index in range()] --> list comprehension


for r in m3:
    print(*r)

"""
for i in range(len(m1)):
    for j in range(len(m1[i])):
        m3[i][j] = m1[i][j] + m2[i][j] 
"""

m3 = [ [m1[i][j]+ m2[i][j] for j in range(len(m1[0]))] for i in range(len(m1)) ]     
for r in m3:
    print(*r)