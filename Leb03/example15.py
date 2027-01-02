scores = [80 , 90 , 85]

def calculate_avg(score):
    total = 0 
    for i in score:
        total += i
    return total / len(scores)

result = calculate_avg(scores)
print("Avg:", result)