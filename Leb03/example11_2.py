score = {"Dara" : 80 , "Sokha" : 45 , "Bopha" : 90}

print("keys:")
for key in score.keys():
    print(key)

print("Values:")
for value in score.values():
    print(value)
print("keys and values:")
for key , value in score.items():
    print(key , value)