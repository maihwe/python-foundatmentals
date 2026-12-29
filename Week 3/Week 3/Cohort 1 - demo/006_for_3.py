"""
There are situations where you need to execute a set of statements
repeatedly, for example:
Check a list of products and ses if each product is eligible for discount
Test the marks of students in Python and print them in descending order
Test all requests and categorize them into priority/standard
Print the labels for shipping parcles for today's deliveries
--------
In thse situations, we may execute the code:
- either until a condition is met/unmet
- or a fixed numebr of times (which is also a condition on count of execution)
"""

"""
for loop - any conidiotn can be written ins this

for condition: #tiill the time condition is TRUE, typically a counter
    then-do-this-1
    then-do-this-2
    then-do-this-3
"""

"""
Print the first 10 natural numbers
"""

start = int(input("Starting value: "))     # lower limit of the loop
end = int(input("Ending value: "))     # upper limit of the loop
step = int(input("Step size: "))     # upper limit of the loop

# counter-driven loop
for i in range (start, end, step):  # test condition to exit the loop
    # s, s+1, s+2, s+3, ..., e-2, e-1
    print(i)

print(f"{'-'*10}")
print(f"After the loop: {i}")
