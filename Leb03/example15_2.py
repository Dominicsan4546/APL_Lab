scores = [45 , 80 , 50 , 35 , 90]

def get_passing_score(score):
    passing_score = []
     
    for i in score:

        if i >= 50:

            passing_score.append(i)

    return passing_score



print("Passing score:" , get_passing_score(scores))
