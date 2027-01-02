student = {"name" : "dara" , "age" : 20 , "score" : 85}

student["score"] = 90
student["class"] = "M2"
print(f"updated:{student}")

student.pop("age")
print(f"After removed{student}")

print("Email:", student.get("email" , "Not provided"))