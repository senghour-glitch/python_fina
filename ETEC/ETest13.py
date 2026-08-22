class Preson:
    def __init__(self,name,gender,age):
        self.__name=name
        self.__gender=gender
        self.__age=age
    def showData(self):
        print(self.__name)
        print(self.__gender)
        print(self.__age)
person=Preson("Poy","Male",19)
person.showData()
# class Studen:
#     def __init__(self,name,gender,age,grade):
#         self.__name=name
#         self.__gender=gender
#         self.__age=age
#         self.__grade=grade
#     def Outputdata(self):
#         print(self.__name)
#         print(self.__gender)
#         print(self.__age)
#         print(self.__grade)
# studen=Studen("da","Male",20,"A")
# studen.Outputdata()
# class Student:
#     def __init__(self,name,age,grade):
#         self.__name=name
#         self.__age=age
#         self.__grade=grade
#     def show_info(self):
#         print(f"Name: {self.__name}")
#         print(f"Age: {self.__age}")
#         print(f"Grade: {self.__grade}")
#     def is_passed(self):
#         if self.__grade >= 50:
#             print(f"{self.__name} passed the exam.")
#         else:
#             print(f"{self.__name} failed the exam.")
# student1 = Student("Sophea", 18 , 90)
# student2 = Student("Rith", 20, 95)
# student1.show_info()
# student1.is_passed()

# student2.show_info()
# student2.is_passed()
# # interritance
# class Employee:
#     __id=0
#     __name=""
#     __salary=0
#     def setID(self,id):
#         self.__id=id
#     def getID(self):
#         return self.__id
#     def setName(self,name):
#         self.__name=name
#     def getName(self):
#         return self.__name
#     def setSalary(self,salary):
#         self.__salary=salary
#     def getSalary(self):
#         return self.__salary
# em=Employee()
# em.setID(13)
# em.setName("Dara")
# em.setSalary(1000)
# print(f"ID :{em.getID()}")
# print(f"Name: {em.getName()}")
# print(f"Salary: {em.getSalary()}")
# # interitance
# class Preson:
#     __id = 0
#     __name=""
#     __gender = ""
#     __age = 0
#     def __init__(self,id,name,gender,age):
#         self.__id=id
#         self.__name=name
#         self.__gender=gender
#         self.__age=age
#     def show(self):
#         print("ID:",self.__id)
#         print("Name:",self.__name)
#         print("Gender:",self.__gender)
#         print("Age:",self.__age)
# class Student(Preson):
#     pass
# stu=Student(1,"Hour","Male",20)
# stu.show()
# # polymorphism
# class Maht:
#     def numbers(self, *args):
#         return sum(args)
# math=Maht()
# print(math.numbers(10,20,30,40))
# print(math.numbers(10,20,30,40,50,60,))
# # overloding
# class Animal:
#     def __init__(self,name,gender):
#         self.__name=name
#         self.__gender=gender
#     def showData(self):
#         print("Name:",self.__name)
#         print("Gender",self.__gender)
# class Dog(Animal):
#     def __init__(self, name, gender,age):
#         super().__init__(name, gender)
#         self.__age=age
#     def showData(self):
#         super().showData()
#         print("Age:",self.__age)
# dog=Dog("KIKI", "Male",4)
# dog.showData()
# # Abstraction
