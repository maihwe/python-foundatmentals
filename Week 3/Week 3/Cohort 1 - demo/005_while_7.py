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
while loop - any conidiotn can be written ins this

while condition: #tiill the time condition is TRUE, the loop will contunue
    then-do-this-1
    then-do-this-2
    then-do-this-3
"""

"""
Enter the names of some fruits, until you enter "end"
"""

f_name = ''
fruits = ''

print("Enter the names of some fruits, until you enter 'end'")
while f_name != 'end':  # test condition to exit the loop - sentinel value
    f_name = input("Enter a fruit name: ")
    if f_name != 'end':
        fruits += ", " + f_name

print(f"you like {fruits}")

