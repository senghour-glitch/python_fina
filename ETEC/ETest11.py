# Dictionary

user = {
    1: {
        "name": "Poy",
        "gender": "Male",
        "age": 19
    },
    2: {
        "name": "Soy",
        "gender": "Female",
        "age": 18
    },
    3: {
        "name": "Heng",
        "gender": "Male",
        "age": 19
    }
}

id = int(input("Input Id: "))

if id in user:
    print(f"Id: {id}")
    print(f"Name: {user[id]['name']}")
    print(f"Gender: {user[id]['gender']}")
    print(f"Age: {user[id]['age']}")
else:
    print("Id not found")