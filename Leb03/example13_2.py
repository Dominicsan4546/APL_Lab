square = []

for number in range(1 , 6):
    square.append(number*number)
print("Traditional loop:" , square)

square = [number * number for number in range(1, 6)]
print("List Comprehension:", square)