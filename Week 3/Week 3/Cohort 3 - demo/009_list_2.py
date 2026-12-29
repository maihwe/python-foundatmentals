"""
"""

# list initialization at definition time
l = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150]
print(*l)

# empty list
l = []
# assigning the values after creating an empty list
for i in range(15):  # i will range from 0 to 15-1 (14)
    l.append( (i+1)*10 )

print(l)

# initialize the list at the time of defining it - using list comprehension
"""
l = [ expr for i in range(n)]
where expr is any expression
"""
l = [ (i+1)*100  for i in range(15) ]

print(*l)


l.remove(400)
print(*l)

l = [ 10, 15, 20, 25, 10, 20, 15, 35, 60]
l.remove(15)
print(*l)

l.remove(15)
print(*l)

ele = l.pop()
print(ele)
print(*l)

print(l.index(20))
l.pop(l.index(20))
print(*l)