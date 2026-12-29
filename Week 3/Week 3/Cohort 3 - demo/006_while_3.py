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

The while loop

initial-setup
while true-condition:
    do-this-1
    do-this-2
    test and change the condition
"""

"""
print all numbers form start to end, in reverse (decreasing order)
"""

# initial setup
print("Countdown loop")
start = int(input("Enter start value: "))
end = int(input("Enter finish value: "))
i = start

print(f"Start: {start}, Finish: {end}, I: {i}")
# while condition
while i >= end:
    print(f"{i}")

    # change the loop variable
    i = i - 1
print(f"Start: {start}, Finish: {end}, I: {i}")