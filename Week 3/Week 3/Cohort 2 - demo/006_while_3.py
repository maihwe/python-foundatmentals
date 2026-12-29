"""
There are times when we need to execute some part of code repeatedly.
For example, when:
- testing if the products in the cart have special coupon applicable
- listing all the customers in an area in the descending order of their order value
- classifying the order based on shipment category stardard vs express
- printing the shipping labels for outgoing orders
"""

"""
Loops allow us to execute the same set of code ins again till the time the
condition is true. Once the condition becomes false, the loop discontinues.
- Condition driven loops - (while loop)
- Counter driven loops (special type of condition) - (while and for)
"""

"""
While Loop

initial setup       # needed as the initial condition may not be true otherwise

while condition-is-true:    # any type of condition
    do-this-1
    do-this-2
    do-this-3
    change-the-condition    # if condition does not update, the loop runs indefinately    
"""

"""
print the first 10 natural numbers
"""

end = int(input("Enter the last value: "))        # final value for the loop
start = int(input("Enter the starting value: "))
step = int(input("Enter the step size value: "))
i = start           # loop counter

print(f"Entering the loop with: {i}")
while i <= end:
    print(f"{i}")
    #i = i + step   # update the loop counter
    i += step   # update the loop counter

print(f"{'-'*10}")
print(f"After the loop: {i}")
