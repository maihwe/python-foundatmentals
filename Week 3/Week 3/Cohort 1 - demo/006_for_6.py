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
Stopping the loop mid-way
"""

start = int(input("Start: "))      # lower limit of the loop
end = int(input("Finish: "))         # upper limit of the loop
step = int(input("Step: "))        # upper limit of the loop

fruits = ''
f_name = ''

# counter-driven loop
for i in range (start, end+1, step):
    f_name = input("Fruit name: ")
    if (f_name == 'end'):
        break
    fruits += f_name + ", "
else:
    print(f"Inside the else of the loop fruits: {fruits}")

print(f"{'-'*10}")
print(f"After the loop fruits: {fruits}")
