"""
A dictionary is like the name suggests, a pair of names and values. Names are unique so that
anyone can search for the values, just like a dictionary.
"""

d = {"Cohort 1": 'Tue, 10 AM WAST',
     "Cohort 2": 'Tue, 2 PM WAST',
     "Cohort 3": 'Wed, 10 AM WAST',
     "Cohort 4": 'Wed, 2 PM WAST'
     }

print(d)

for k in d.keys():
    print(f"{k} has value {d[k]}")


print(f"{'*'*10}")
for item in d.items():
    print(f"{item}")