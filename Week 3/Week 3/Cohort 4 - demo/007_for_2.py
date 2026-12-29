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

start = int(input("Enter start: "))
end = int(input("Enter finish: "))
step = int(input("Step size: "))


#for i in range(start, end):  # from start to end-1 (UP TO end)
for i in range(start, end+1, step):  # from start to end (INCLUDING end)
    print(f"{i}")

print(f"After the loop: {i}")