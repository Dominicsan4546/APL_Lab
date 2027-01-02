score = {"Dara" : 80 , "Sokha" : 45 , "Bopha" : 90}

for name , score in score.items():

    if score >= 50:
        print(name, "Pass")
    else:
        print(name, "Fail")