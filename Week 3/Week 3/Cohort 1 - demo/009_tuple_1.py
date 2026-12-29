t = (1, 2, 3, 4)
print(t)

print(t[0])
print(t[-1])

"""
d = {
    "id": 123,
    "name": "mudit",
    "city": "jaipur"
}


for item in d.items():
    print(item)
    #print(f"{item[0]}, {item[1]}")
"""


"""
def min_max(l):
    max = 0
    min = 100
    for i in l:
        if max < i: max = i
        if min > i: min = i

    return (min, max)

l = [12, 13, 10, 15, 18, 12, 14, 10, 9, 15, 18]
print(min_max(l))
"""


a = 10
b = 20
c = 30
print(f"{a}, {b}, {c}")
(a, b, c) = (b, c, a)
print(f"{a}, {b}, {c}")