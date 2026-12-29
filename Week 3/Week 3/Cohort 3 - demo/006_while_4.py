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
input names of places and add them in a single string, until the user types 'end'
"""

# initial setup
print("Enter city name ('end' to terminate)")
cities  = ''
city = ''

while city.lower() != 'end':
    city = input("City ('end' to finish): ")
    if city.lower() != 'end':
        # cities += city + ", "
        cities = cities + city + ", "

        """
        a = a op b
        a op= b

        a = a ** b
        a **= b
        """

print(cities)