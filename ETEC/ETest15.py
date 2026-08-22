class Employuee:

    def __init__(self, code=0, name="",sex="",salary=0):
        self.__code = code
        self.__name = name
        self.__sex = sex
        self.__salary = salary

    def Input_data(self):
        self .__code = int(input("Empioyee code is :"))
        self .__name = input("Employee name is:")
        self .__sex = input("Employee sex is :")
        self .__salary = float(input("Employee salary is :"))
    
    def Output_data(self):
        print("Code is : ", self.__code)
        print("Name is : ", self.__name)
        print("Sex is : ", self.__sex)
        print("Salary is : ", self.__salary)
employee=Employuee()

employee.Input_data()
employee.Output_data