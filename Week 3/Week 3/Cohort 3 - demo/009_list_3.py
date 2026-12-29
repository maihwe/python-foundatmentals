"""
make a list of names and then remove the name that appears more than once
"""

l = []

while True:
    name = input("enter name ('END' to finish): ")
    if name.lower() == 'end': break
    l.append(name)

print (*l)  # un packs the list for printing

name = input("Enter the name to remove from the list: ")

i = l.index(name)
print(*l)
while i < len(l):
    l.pop(i)
    print(*l)
    i = l.index(name)