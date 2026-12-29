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
While Loop - condition driven

Take the names of some products in mixed case, and then one-by-one transform in to capital letters. Take the input 
unless the user types in 'end'
"""

f_name = ''
fruits = ''

print("Enter fruit names - enter 'end' to finish.")

while f_name != 'end':
    f_name = input("Fruit name: ")
    if f_name != 'end':
        fruits += f_name + ", "

print(fruits)
