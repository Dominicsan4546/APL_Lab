score = [45 , 80 , 50 , 35 , 90]
passed = 0 

for i in score:
    if(i >= 50):
        print(f"Passing score:{i}")
        passed +=1

print(f"Students Passed:{passed}")  