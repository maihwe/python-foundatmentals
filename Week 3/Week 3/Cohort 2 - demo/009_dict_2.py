"""
A dictionary works exactly like a physical dictionary - there is only one named entry (keY)
for each element, and with each is associated its desc/value/meaning. The keys are unique,
but the values can overlap or duplicate.
You search ina. dictionalry by the Key (word) not its poistion/index.
"""
"""
p = {
    'p_id': 'SKU-001',
    'p_name': 'Wireless Mouse',
    'p_price': 12.99,
    'p_qty': 125,
}

for key in p.keys():
    print(p[key])
"""


cust = {
    'name': 'Mudit',
    'id': 'c_101',
    'phone': ['123456', '987654'],
    'city': 'Jaipur'
}

for key in cust.keys():
    if isinstance(cust[key], list):
        print(key, end = ": ")
        for item in cust[key]:
            print(item, end = ", ")
        print()
    else:
        print(key, ": ", cust[key])