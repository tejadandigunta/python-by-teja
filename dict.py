#Dictionary

#Creating
student = {"name": "Teja",
           "age": 28,
           "city": "Hyderabad"}







#Accessing
print(student["name"])     # Teja
print(student.get("age"))  # 28






#Adding & Updating
student["course"] = "Python"
student["age"] = 22







#Deleting
student.pop("age")







#Methods
student.keys()    # all keys
student.values()  # all values
student.items()   # all items







#Looping
for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(f"{key}: {value}")







#Nested dictionary
students = {
    "teja": {"age": 22,
             "city": "Hyderabad"},
    "ram":  {"age": 23,
             "city": "Chennai"}
}
print(students["teja"]["city"])
# Hyderabad





