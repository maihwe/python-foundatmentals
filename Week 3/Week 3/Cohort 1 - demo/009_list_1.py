l = [] # emapty list
l = ['AM', "AS", """AT""", '''AK''']  # list of student names in a cohort
print(l)


l_scores = [12, 15, 10, 18, 19, 20, 17, 18, 19]
print(l_scores)

total_score = 0
avg_score = 0

for score in l_scores:
    total_score += score

avg_score = total_score / len(l_scores)

print(f"The total score of {len(l_scores)} students is {total_score} with an average score of {avg_score}")

print (*l_scores)