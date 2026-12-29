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
For Loop - counter driven

for counter-condition-is-true:
    do-this-1
    do-this-2

for example, find the cube of the first  n numbers
"""

n = int(input("Enter the upper limit: "))

for i in range (1, n):    # i will run from 1, 2, 3, ..., (n-1) - not n
    print(f"{i}-cubed = {i*i*i}")