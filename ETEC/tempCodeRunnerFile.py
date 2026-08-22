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
# person.showData()