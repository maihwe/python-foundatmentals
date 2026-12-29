"""
Dictionary:
Word : associated meaning, explanation, similar words, antonyms, usage


Copy: a clone of an existing object, work of art, text or entity.
Duplicate: a clone of an existing object, work of art, text or entity.
"""

"""
product{
    "id": "p_001",
    "name": "mouse",
    "price": 109.55,
    "qty": 100,
    "suppliers": ["s_001", "s_101", "s_221"]
}

products = [product, product, product]
"""

product = {
    "id": "p_001",
    "name": "mouse",
    "price": 109.55,
    "qty": 100
}

print(product)
print(*product)

print(product["name"])

for item in product.items():
    print(item)

k = "name"
print(product.get(k))
print(product[k])

product[k] = "keyboard"
print(product)