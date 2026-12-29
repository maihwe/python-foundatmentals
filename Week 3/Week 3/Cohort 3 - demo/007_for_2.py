"""
many times we need to execute a piece of code repeatedly for a fixed number of times,
or till some condition is holding. For example,
- process all orders and categorize them into standard vs express delivery
- there are 500 feedbacks for a webinar and we need to find the average rating
- there are 30 orders waiting for printing of shipping labels
- add all new products to the product catalog and update the price of all existing products
"""

"""
Loops are a mechanism to do the work repeatedly, and they can continue either till a condition becomes false or
the number of times lapses.
- condition-driven loops
- counter driven loop (special type of condition)

The for loop

for i in range:
    do-this-1
    do-this-2
"""

# initial setup
start = int (input("Enter start: "))
end = int (input("Enter finish: "))
step = int (input("Enter step: "))

print("before 1st for loop")
for i in range (start, end, step):
    print(f"{i}")

print("before 2nd for loop")
for i in range (end, start, -step):
    print(f"{i}")