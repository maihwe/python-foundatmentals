"""
FUNCTION GCD(a, b)
    IF b == 0 THEN
        RETURN a
    ELSE
        RETURN GCD(b, a MOD b)
    END IF
END FUNCTION
"""


def gcd(a, b):
    #print(f"a {a}, b {b}, a MOD b {a % b}")
    if b == 0: return a
    return gcd(b, a % b)


a = 49
b = 35
if gcd(a, b) == 1:
    print(f"{a} and {b} are co-prime numbers")
else:
    print(f"GCD({a}, {b}) is {gcd(a, b)}")