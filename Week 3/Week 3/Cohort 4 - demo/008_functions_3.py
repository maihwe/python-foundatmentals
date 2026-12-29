"""
find the factorial of a +ve integer

n! = n * (n-1) * (n-2) * ... * 2 * 1
(n-1)! = (n-1) * (n-2) * ... * 2 * 1
So,
n! = n * (n-1)!   # Re-occurence of the function in its own definition
# recursive function, recursion

Where, n! = 1, if n = 1 or 0
"""

def factorial(n: int):
    # Always test the base condition
    # where the answer is available direclty
    # n! = 1, if n = 0 or 1

    if n == 0 or n == 1: return 1
    return n * factorial(n-1)


"""
no = int(input("Enter a number: "))
print(f"{no}! = {factorial(no)}")
"""

"""
Find the factorial of all numbers from a to b
"""

def factorials(a, b):
    for i in range(a, b+1):
        print(f"{i}! = {factorial(i)}")

a = int(input("Enter start: "))
b = int(input("Enter finish: "))
factorials(a, b)