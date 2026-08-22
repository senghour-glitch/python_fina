# Tuple
Fruit =()
Fruit = ("Apple", "Banana", "Chrry", "Orange")
print(Fruit)
# Set
number = {1,2,3,1,2,3}
print(number)
# Distionary
Student = {
    "id":1,
    "name":"Poy",
    "gender":"Male",
    "age":19
}
print(Student["name"])
print(Student)


# Exersice
# =====  Tuple =====
students = ("Sok", "Dara", "Rina", "Vanna", "Lina")

print("=== Tuple ===")
print("Students:", students) #print all student
print("Third student:", students[2]) # print Rina

# =====  Set =====
numbers = {10, 20, 30, 20, 40, 50}

print("\n=== Set ===")
print("Number :", numbers) # print all number 

numbers.add(60) # input number 60 in set
numbers.remove(20) #delete number 20 in set

print("Updated Set:", numbers)


# =====  Dictionary =====
student = {
    "Name": "Sok",
    "Age": 20,
    "Major": "IT"
}

print("\n=== Dictionary ===")
print("Student Info:", student)
print("Major:", student["Major"])

#add GPA
student["GPA"] = 3.8
print("Updated Dictionary:", student)

