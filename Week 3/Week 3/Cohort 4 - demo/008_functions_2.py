"""
print a character pattern with a single char printed N times
"""

def print_pattern(ch: str = '*', no: int = 10):
    print(f"{ch * no}")


print_pattern('@', 5)
print_pattern('$')
print_pattern()
print_pattern(no = 15)


"""
for i in range(10):
    print_pattern('*', i)
"""