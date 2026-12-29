"""
Define a list of products with their details like product id, name, category, and qty.
"""

l = []
end = False

print("Enter product details (enter 'END' for product name to end)")
while end == False:
    p_name = input("Product name ('END' to finish): ")
    if p_name.upper() == 'END': break
    p_id = input("Product ID: ")
    p_price = float(input("Product price: "))
    p_qty = int(input("Product stock: "))

    p = {"Name": p_name, "ID": p_id, "Price": p_price, "Stock": p_qty}
    l.append(p)


for p in l:
    print(f"{p['Name']} at ${p['Price']}")