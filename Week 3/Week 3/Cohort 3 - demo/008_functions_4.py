
"""
Find all the prime numbers between start and finish
"""

def is_prime(no):
    """
    Any number is prime if it divisible by 1 and itself.
    50
    
    divide the number from 2 to square_root(no) and see if you get 0 as remainder.
    In case of a 0 remainder, the number is composite, else the number is prime.
    """

    sqrt = int(no ** 0.5)
    for i in range(2, sqrt+1):
        if no % i == 0:
            return False
    
    return True


def list_primes(start, finish):
    for i in range(start, finish+1):
        if is_prime(i): print(f"{i} is a prime number")

"""
print(f"35: {is_prime(35)}")
print(f"37: {is_prime(37)}")
print(f"103: {is_prime(103)}")
print(f"107: {is_prime(107)}")
print(f"200: {is_prime(200)}")
"""

start = int(input("Enter start: "))
finish = int(input("Enter finish: "))
list_primes(start, finish)