"""
A dictionary works exactly like a physical dictionary - there is only one named entry (keY)
for each element, and with each is associated its desc/value/meaning. The keys are unique,
but the values can overlap or duplicate.
You search ina. dictionalry by the Key (word) not its poistion/index.
"""

id = ''
name = ''
phone = ''
exp_yrs = 0
skills = []
employees = []

end = False

print("Enter employee details ('END' for ID to finish)")
while end == False:
    id = input("Enter emp ID ('END' to finish): ")
    if id.upper() == 'END': break
    name = input("Enter emp name: ")
    phone = input("Enter emp phone: ")
    exp_yrs = int(input("Enter emp experience: "))
    print("Enter employee skills ('-' finish)")
    skills = []
    while True:
        skill = input("New Skill: ")
        if skill == '-': break
        skills.append(skill)

    emp = {
        "id": id,
        "name": name,
        "phone": phone,
        "exp": exp_yrs,
        "skills": skills
    }
    employees.append(emp)


for emp in employees:
    print(emp)