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
Write a function to find the cube of a number
"""

def cube(n):
    return n * n * n


def cubes(n):
    for i in range(1, n+1):
        print(f"{i} cubed is {cube(i)}")

# find the cubes of all nos on feedback
print('Finding cubes up to 8');
cubes(8)