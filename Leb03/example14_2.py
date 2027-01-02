students = [
    {"name": "Dara" , "score": 80},
    {"name": "Sokha" , "score": 45},
    {"name": "Bopha" , "score": 90},
    ]
for i in students:
    name = i.get("name")
    score = i.get("score")
    if score >= 50:
        print(name , score , "Pass")
    else:
        print(name , score , "Fail")