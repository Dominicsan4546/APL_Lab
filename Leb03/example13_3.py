scores = [45, 80 , 50 , 35 , 90]
passing_scores = []

for i in scores :

    if i >= 50:
        passing_scores.append(i)

print("Tranditional loop:", passing_scores)

passing_scores = [i for i in scores if i >= 50]

print("List Comprehension:", passing_scores)