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
convert all names to uper case and add them to a string.
stop when the user enters 'end' (sentinel value)
"""

#initial setup
name = ''
names = ''
end = False     # flag for condition

#condition
while end != True:
    name = input("Enter a name: ")
    #check and update condition
    if name.lower() == 'end':
        end = True
    else:
        names += name.upper() + ", "

print(f"{names}")