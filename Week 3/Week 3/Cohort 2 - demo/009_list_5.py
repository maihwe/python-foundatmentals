"""
List of scores out of 20 in Python test and you want to find the total score of the class,
average score, the maximum score and min score.
"""

l_scores = []
i = 0
total = 0
avg = 0.0
max_score = -1
min_score = 21
end = False

print("Enter scores for sPythin out of 20 (-1 to finish)")
while end == False:
    score = int(input("Enter score (-1 to end): "))
    if score < 0: break
    l_scores.append(score)
    total += score

avg = total / len(l_scores)

for i in range(len(l_scores)):
    if max_score < l_scores[i]: max_score = l_scores[i]
    if min_score > l_scores[i]: min_score = l_scores[i]

print(f"Number students: {len(l_scores)}")
print(f"Total Score: {total}")
print(f"Average Score: {avg}")
print(f"Max Score: {max_score}")
print(f"Min Score: {min_score}")