"""
A function is a named block of code and becuase it has a name, it can be accessed
from any other opart of the code.
For example, we can test if each product is eligible for discount.
- Create a function to add a product
- Create a function to edit a product
- Create a function to remove product
- Create a function to print desc
"""

"""
def func_name(prama-list)
    do-this-1
    do-this-1
    do-this-1
    return (safe) instance
"""

def cube(no):
    return no * no * no


def factorial(n):
    # n * (n-1) * (n-2) * ... * 2 * 1
    if n == 1 or n == 0:
        return 1
    return n * factorial(n-1)   # re-occurence of the function within itself
    #recursive functions


def factorial_n(n):
    for i in range(n+1):
        print(f"{i}! = {factorial(i)}")

"""
====================
Function overloading
"""
def print_pattern(char, times):
    print(f"{char * times}")


def print_pattern(char = '*', times = 10):  # function with default values
    print(f"{char * times}")
    print(f"Char: {char} | Times: {times}")




