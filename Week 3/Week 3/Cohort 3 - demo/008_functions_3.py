
"""
def func_name([arguments or parameters]):
    do-this-1
    do-this-1
    do-this-1
    [return result]
"""

def print_pattern(char, times):
    print(f"{char * times}")

def print_pattern(char:str = '*', times:int = 10):
    #print(f"{char * times}")
    return f"{char * times}"



print_pattern('*', 20)
print_pattern()
print_pattern('@')
print_pattern('6', 30)
print_pattern(times = 15, char = '^')
print_pattern(40, '~')
print(print_pattern('#', 50))