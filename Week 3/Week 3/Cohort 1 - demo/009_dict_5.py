"""
Define a record of a customer with more than one phone number
"""

cust = {"Name": "Mudit",
        "ID": "C-123",
        "City": "Jaipur",
        "Phone": ['123456', '987654']
        }

print(cust)
print(cust["Phone"])
print(cust["Phone"][0])