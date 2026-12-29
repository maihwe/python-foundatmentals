"""
Define a record of a customer with more than one phone number and multiple delivery addresses
"""

addr1 = {"Type": "Home",
         "Building No": "111",
         "Street": "Park Avenue",
         "City": "New York",
         "Postal Code": "112112",
         "Country": "USA"
         }
addr2 = {"Type": "Work",
         "Building No": "999",
         "Street": "Hollywood Boulevard",
         "City": "Los Angeles",
         "Postal Code": "998877",
         "Country": "USA"
         }
"""
cust = {"Name": "Mudit",
        "ID": "C-123",
        "Phone": ['123456', '987654'],
        "Home": addr1,
        "Work": addr2
        }

print(cust)
print(cust["Phone"])
print(cust["Phone"][0])
print(cust["Home"]["City"])
print(cust["Work"]["City"])
"""

cust = {"Name": "Mudit",
        "ID": "C-123",
        "Phone": ['123456', '987654'],
        "Addressses": [addr1, addr2]
        }

print(cust)
print(cust["Phone"])
print(cust["Phone"][0])
print(cust["Addressses"][0]["City"])