"""
Define a product and take input of some products then print them
"""

p = {
    "id": "",
    "name": "",
    "price": 0.0,
    "qty": 0,
    "suppliers": []
}

l_products = []

print("Enter product details ('END' for Id to finish)")
while True:
    id = input("Product ID ('END' to finish): ")
    if id.lower() == "end": break
    name = input("Product Name: ")
    price = float(input("Product Price: "))
    qty = int(input("Product Stock: "))
    sup = []
    while True:
        s = input("Enter supplier code ('-' to finish): ")
        if s == '-': break
        sup.append(s)

    p["id"] = id
    p["name"] = name
    p["price"] = price
    p["qty"] = qty
    p["suppliers"] = sup.copy()
    
    l_products.append(p.copy())
    p.clear()


for prd in l_products:
    print(prd)