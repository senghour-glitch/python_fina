#user Registation intreface:

name = input("Enter your name : ")
email = input("Enter Your Email : ")
password = input("Enter Your Password : ")
Skill = input("Enter Your Skill : ")
education = input("Enter Your Education : ")
ph = input("Enter Your Phone Number : ")

user_input = {
    "Name": name,
    "Email": email,
    "Passeord": password,
    "skill": Skill,
    "Education": education,
    "Phone Number": ph
}

for i ,j in user_input.items():
    print(i)