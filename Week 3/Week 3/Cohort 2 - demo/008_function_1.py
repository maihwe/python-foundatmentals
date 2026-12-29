"""
Sometimes, a set of instrction is needed to be executed from different places. For example,
you may need the login service to log in to your university account, attendance system, Pluralsight
portal, or FMoE's application portal.
instead of creating the login code at each place, we can create common set of code and give it a
name like login_service(). This is a function, and as it has a name, it can be "called" from any code.
"""

"""
def func_name([parameter list]):
    do-this-1
    do-this-2
    do-this-3
    [return value]

func_name([args])
"""


def cube(n):
    return n*n*n

def cubes(no):
    for i in range (1, no+1):
        print(f"{i} cubed is {cube(i)}")

"""
no  = int(input("number to cube: "))
cubes(no)
"""

# function with default args - that can be used as overloaded functions
def print_chars(char = '*', times = 10):
    print(f"{char * times}")

print_chars('#', 5)
print_chars('@')
print_chars(times = 5, char = '=')
print_chars()


def month(mon):
    if mon == 1: return "Jan"
    elif mon == 2: return "Feb"
    elif mon == 3: return "Mar"
    elif mon == 4: return "Apr"
    elif mon == 5: return "May"
    elif mon == 6: return "Jun"
    elif mon == 7: return "Jul"
    elif mon == 8: return "Aug"
    elif mon == 9: return "Sep"
    elif mon == 10: return "Oct"
    elif mon == 11: return "Nov"
    elif mon == 12: return "Dec"

def print_date(yr = 2026, mn = 10, dt = 27, fmt='dd-MON-yyyy'):
    if fmt == 'dd-MON-yyyy':
        print(f"{dt}-{month(mn).upper()}-{yr}")
    elif fmt == 'dd-Mon-yyyy':
        print(f"{dt}-{month(mn)}-{yr}")
    elif fmt == 'Mon dd, yyyy':
        print(f"{month(mn)} {dt}, {yr}")
    elif fmt == 'dd/mm/yyyy':
        print(f"{dt}/{mn}/{yr}")

print_date()
print_date(yr = 2027)
print_date(yr = 2030, dt = 12)
print_date(yr = 2025, mn = 12, dt = 1)
print_date(yr = 2025, mn = 12, dt = 1, fmt = 'dd/mm/yyyy')
print_date(dt = 1, fmt = 'Mon dd, yyyy', yr = 2020, mn = 3)


def factorial(n):
    # recursive functions -  the fucntion appears in its own definition
    # n! = n * (n-1) * (n-2) * ... * 2 * 1
    # 1! and 0! are always 1
    # OR
    # n! = n * (n-1)!

    if n == 1 or n == 0:    return 1
    return n * factorial(n-1)

def factorials(n):
    for i in range (1, n+1):
        print(f"{i}! = {factorial(i)}")


factorials(10)