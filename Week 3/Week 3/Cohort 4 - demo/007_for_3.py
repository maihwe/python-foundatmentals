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
print the number in decreasing order in any step size
"""

start = int(input("Enter start: "))
end = int(input("Enter finish: "))
step = int(input("Step size: "))


for i in range(end, start-1, step):  # from end to start (INCLUDING start)
    print(f"{i}")

print(f"After the loop: {i}")