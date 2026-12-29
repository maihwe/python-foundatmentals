"""
Define a product with its price and allow for search of the product to display its
current price.
"""

product = {"p_id": 'SKU-001',
            "p_name": 'Wireless Mouse',
            "p_category": 'Computer Accessory',
            "price": 15.99,
            "in_stock": True,
            "qty": 125
            }

# print(f"{product}")

print(f"Attribute: Value")
for k in product.keys():
    print(f"{k}: {product[k]}")