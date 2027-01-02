items = ["Rice" , "Milk" , "Egg"]

items.append("Banana")
print("After Append:", items)

items.insert(1 , "Fruit")
print("After insert:", items)

items[0]= "Noodles"
print("After Update:", items)

items.remove("Milk")
print("After Remove:", items)

items.sort()
print("After Sort:", items)