"""
A function is a name given to a set of instrutions that can be invoked
 or called from any other location in the code.
For example, you want to apply discount based upon the order history and
current order value. So, to check the order history you can define a 
function that will take the customer ID and the period, and will provide
you their order history. 
Now, this fucntion can also be called when the customer thmeselves want
to see the past orders and repeat an earlier purchase or to dispute
a purchase based on theie experiecne.
instead of writing the code to access the order history at each place,
you make a function, and allow everyone to use it. You set it up in a 
manner that it becomes universal like input() or print() functions.
"""

"""
Function defined

def func_name([argument list]):  # parameters the function will process
    do-this-1
    do-this-1
    [return result]
    

Function call

result = func_name([arguments])
"""

"""
find the cubes of all numbers between a and b
"""

def cube(n: float):
    return n * n * n

def cubes(a, b):
    for i in range(a, b+1):
        print(f"{i} cubed is {cube(i)}")


cubes(3, 7)
