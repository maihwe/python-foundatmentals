"""
Sometimes you need a functionality to be executed from different places in the code. For example,
a login validation is needed by the login page, appointments, flight schedule, refund authorization.
If you make seperate set of code at all p[alces, it cannot be updated at the same time, as well as 
they all may follow a differnet and therefore incompatible login instructions.

You create a set of instructions, and give them a name - called function. becuase it has a name, it
can be referred to by any area in your code.
"""

"""
def func_name([arguments or parameters]):
    do-this-1
    do-this-1
    do-this-1
    [return result]
"""

"""
Write a function to find the factorial of a number
n! = n * (n-1) * (n-2) * ... * 2 * 1
if N is 1, 0, n! = 1

n! = n * (n-1)!
Recursive function - where the functions re-occurs within its own definition
"""

def factorial(n):
    if n == 1 or n == 0: return 1
    return n * factorial(n-1)


def factorials(n):
    for i in range(1, n+1):
        print(f"{i}! = {factorial(i)}")

# find the cubes of all nos on feedback
print('Finding factorials up to 20');
factorials(20)