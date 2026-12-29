"""
Take input of student scores in a list and find the highest and the least scores
use the enumerator and the index style of accessing the elements
"""

i = 0  # index variable
l_scores = []  # an empty score list
max_score = 0
min_score = 100

print("Enter the scores of 10 students:")
for i in range(10):     # i -> 0-9, 10 elements - indexed list access, read/write
    l_scores.append(int(input("Enter score for student: ")))

print (l_scores)

for score in l_scores:   # enumerator access - read-only access of the list elements
    if max_score < score: max_score = score
    if min_score > score: min_score = score

print(f"Max score in the class: {max_score}")
print(f"Min score in the class: {min_score}")