scores = []

for i in range(3):
    print("Student" , i + 1)
    score = int(input("Enter score: "))
    scores.append(score)

print(f"All score: {scores}")