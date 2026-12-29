
a = set()
b = set()

for i in range (10):
    a.add((i+1) * 3)

i = 0
for i in range (10):
    b.add((i+1) * 5)

print(a)
print(b)
print(a.intersection(b))
print(a.union(b))
print(a.difference(b))