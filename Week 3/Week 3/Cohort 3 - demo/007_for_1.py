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

"""
print all numbers form 1 to 10
"""

# initial setup
start = 1
end = 10

print("before 1st for loop")
for i in range (start, end+1):
    # range (s, e) --> s, (s+1), (s+2), ..., (e-1), (e)  | 10-20, 20-30, 30-40
    print(f"{i}")

print("before 2nd for loop")
for i in range (end):
    # range (e) --> 0, 1, 2, ..., (e-1)
    print(f"{i}")