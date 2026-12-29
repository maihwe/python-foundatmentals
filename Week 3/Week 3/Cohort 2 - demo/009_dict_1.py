"""
A dictionary works exactly like a physical dictionary - there is only one named entry (keY)
for each element, and with each is associated its desc/value/meaning. The keys are unique,
but the values can overlap or duplicate.
You search ina. dictionalry by the Key (word) not its poistion/index.
"""

d = {
    "Anglet": "A small metal tip at the end of show lace",
    "Donut": "A sweet round ring of bread with sweet sauces",
    "Football": "An international sport where 2 teams compete to goal each other",
    "Soccer":  "An international sport where 2 teams compete to goal each other",
    "Doughnut": "A sweet round ring of bread with sweet sauces",
    "Hockey": "A competitive team sport played with a stick and a hockey cub"
}

if d["Football"] == d["Soccer"]:
    print("Football and Soccer are same.")

#print(d)
#for item in d.items():
#    print(item)

for key in d.keys():
    print(f"Key: {key}, Value: {d[key]} ")