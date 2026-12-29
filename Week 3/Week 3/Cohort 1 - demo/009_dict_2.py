"""
Define a product list with its price and allow for search of the product to display its
current price.
"""

products = {"Mouse": 2.99,
            "Keyboard": 12.99,
            "Monitor": 100,
            "HDD": 170.5,
            "RAM": 112,
            "Cabinet": 25.99,
            }

p = input("Enter product name to get its price: ")
print(f"Current price for {p} is ${products[p]}")