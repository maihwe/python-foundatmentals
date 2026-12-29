"""
Loops
Many times we need to repeatedly execute some set of instructions, to do over the same thing
on different items, objects, or data. for example:
- process multiple order, while there are more unprocessed orders, to categorize them into standard vs express delivery
- there can be N number of labels to be printed befoe the shipments can be senbt out
- there are some customers, print theior names in the decreasing order of the order value in the last 3 months
"""

"""
Loops are of 2 types:
- condition-driven loops - are there any more orders, yes, do this, check again, and repeat
- counter-driven loops - there are N number of orders, print their labels one by one
Counter-driven loops are special conditional loops where the condition is 
controlled by the counter
"""

"""
The while loop

#1 initial setup
- set the condition to true
 -set the counter to initial value

 #2 loop test
 while condition-is-true:
    do-this-1
    do-this-2
    #3 check and update
    check and update the condition variable
"""

"""
print N natural numbers - start to finish
"""

#initial setup
start = int(input("Enter Start: "))
finish = int(input("Enter Finish: "))
step = int(input("Step Size: "))
i = start

"""
print(f"Before the loop: {i}")
#test the condition
while i <= finish:
    print(f"{i}")
    #change
    #i  = i + 1
    i += 1

print(f"After the loop: {i}")
"""

i = finish
print(f"Before the loop: {i}")
while i >= start:
    print(f"{i}")
    i /= step
print(f"After the loop: {i}")