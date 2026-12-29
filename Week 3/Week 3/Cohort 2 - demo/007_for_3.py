"""
For Loop - counter driven

for counter-condition-is-true:
    do-this-1
    do-this-2
"""

"""
take the input of the start value, end value, and the step size to print all number from start-end
"""

start = int(input("Starting value: "))
end = int(input("Last value: "))
step = int(input("Step size: "))

print("using for loop")
for i in range (start, end, step):      # start-end means from start up to (but not including) end
    print(f"{i}-cubed = {i*i*i}")

print("using while loop")
i = start
while i > end:
    print(f"{i}-cubed = {i*i*i}")
    i += step
