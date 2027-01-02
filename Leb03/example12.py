praticipants = ["Dara" , "Sokha" , "Dara" , "Bopha"]
unique_praticipants = set(praticipants)

print("original count:", len(praticipants))
print("unique count:", len(unique_praticipants))

for name in sorted(unique_praticipants):
    print(name)