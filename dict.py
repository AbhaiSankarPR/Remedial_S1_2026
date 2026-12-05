student={"name":"John","age":21,"courses":"Maths"}
print("name :",student["name"])
print(student["age"])
print(student["courses"])
print(student.get("name"))
print(student.get("place"))
print(student.keys())
print("Items:")
print(student.items())
for i,val in student.items():
    print(i,":",val)