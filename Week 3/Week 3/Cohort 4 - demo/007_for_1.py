"""
The while loop

#1 initial setup
- set the condition to true
 -set the counter to initial value

 #2 loop test
 while condition-is-true:
    do-this-1
    #3 check and update
    check and update the condition variable

==========
The for loop

for i in range (start, end, step):
    do-this-1
"""


"""
print the first 10 natural nos
"""

# for i in range(10):     # always processes form 0 to stop-1
for i in range(1, 11):     # processes form 1 to 11-1 (10)
    print(f"{i}")

print(f"After the loop: {i}")