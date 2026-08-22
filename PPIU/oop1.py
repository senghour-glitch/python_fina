# Name : SUY SENGHOUR
# Gmail : CSE2026240019@ppiu.edu.kh
import math
import time
# Exercise 7.1


class rectangle:
    def __init__(self, width=1, height=2):
        self.width = width
        self.height = height

    def getArea(self):
        return self.width * self.height

    def getPerimeter(self):
        return 2 * (self.width + self.height)

    def setWidthAndHeight(self, width, height):
        self.width = width
        self.height = height


def main():
    rectangle1 = rectangle(4, 40)
    rectangle2 = rectangle(3.5, 35.7)
    print("Rectangle 1:\n\
          width: ", rectangle1.width, "\n\
          height: ", rectangle1.height, "\n\
          area: ", rectangle1.getArea(), "\n\
          perimeter: ", rectangle1.getPerimeter())
    print("Rectangle 2:\n\
          width: ", rectangle2.width, "\n\
          height: ", rectangle2.height, "\n\
          area: ", round(rectangle2.getArea(), 2), "\n\
          perimeter: ", rectangle2.getPerimeter())


main()

# Exercise 7.2


class stock:
    def __init__(self, symbol, name, previousClosingPrice, currentPrice):
        self.__symbol = symbol
        self.__name = name
        self.__previousClosingPrice = previousClosingPrice
        self.__currentPrice = currentPrice

    def getSymbol(self):
        return self.__symbol

    def getName(self):
        return self.__name

    def getPreviousClosingPrice(self):
        return self.__previousClosingPrice

    def getCurrentPrice(self):
        return self.__currentPrice

    def getChangePercent(self):
        return ((self.__currentPrice - self.__previousClosingPrice) / self.__previousClosingPrice) * 100

    def setPreviousPrice(self, price):
        self.__previousClosingPrice = price

    def setCurrentPrice(self, price):
        self.__currentPrice = price


intelStock = stock("INTC", "Intel", 20.5, 20.35)
print("The price-change percentage is : ", intelStock.getChangePercent(), "%")
# Exercise 7.3


class Account:
    def __init__(self, id=0, balance=100, annualInterestRate=0):
        self.__id = id
        self.__balance = balance
        self.__annualInterestRate = annualInterestRate

    def getId(self):
        return self.__id

    def getBalance(self):
        return self.__balance

    def getMonthlyInterestRate(self):
        return (self.__annualInterestRate / 100) / 12

    def getMonthlyInterest(self):
        return self.getMonthlyInterestRate() * self.__balance

    def withdraw(self, amount):
        self.__balance -= amount

    def deposit(self, amount):
        self.__balance += amount


def main():
    personalAccount = Account(1122, 20000, 4.5)
    personalAccount.withdraw(2500)
    personalAccount.deposit(3000)
    print("Your personal account information:\n ID:", personalAccount.getId(), "\n balance:", personalAccount.getBalance(
    ), "\n monthly interest rate: ", personalAccount.getMonthlyInterestRate(), "\n monthly interest: ", personalAccount.getMonthlyInterest())


main()
# Exercise 7.4


class Fan:
    slow = 1
    medium = 2
    fast = 3

    def __init__(self, speed=slow, radius=5, color="blue", on=False):
        self.__speed = speed
        self.__radius = radius
        self.__color = color
        self.__on = on

    def getSpeed(self):
        return self.__speed

    def getRadius(self):
        return self.__radius

    def getColor(self):
        return self.__color

    def getOn(self):
        return self.__on

    def setSpeed(self, speed):
        self.__speed = speed

    def setRadius(self, radius):
        self.__radius = radius

    def setColor(self, color):
        self.__color = color

    def setOn(self, on):
        self.__on = on


def main():
    fan1 = Fan(Fan.fast, 10, "yellow", True)
    fan2 = Fan(Fan.medium, 5, "blue", False)
    print(f"Fan(1) information:")
    print(f"Speed: {fan1.getSpeed()}")
    print(f"Radius: {fan1.getRadius()}")
    print(f"color: {fan1.getColor()}")
    print(f"Status: {fan1.getOn()}")
    print()
    print(f"Fan(2) information:")
    print(f"Speed: {fan2.getSpeed()}")
    print(f"Radius: {fan2.getRadius()}")
    print(f"color: {fan2.getColor()}")
    print(f"Status: {fan2.getOn()}")


main()
# Exercise 7.5


class RegularPolygon:
    def __init__(self, n=3, side=1, x=0, y=0):
        self.__n = n
        self.__side = side
        self.__x = x
        self.__y = y

    def getN(self):
        return self.__n

    def getSide(self):
        return self.__side

    def getX(self):
        return self.__x

    def getY(self):
        return self.__y

    def setN(self, n):
        self.__n = n

    def setSide(self, side):
        self.__side = side

    def setX(self, x):
        self.__x = x

    def setY(self, y):
        self.__y = y

    def getPerimeter(self):
        return self.__n * self.__side

    def getArea(self):
        return (self.__n * (self.__side)**2) / (4 * math.tan(math.pi/self.__n))


def main():
    polygon1 = RegularPolygon()
    polygon2 = RegularPolygon(6, 4)
    polygon3 = RegularPolygon(10, 4, 5.6, 7.8)
    print(f"Polygon(1):")
    print(f"Perimeter: {polygon1.getPerimeter()}")
    print(f"Area: {polygon1.getArea()}")
    print(f"Polygon(2):")
    print(f"Perimeter: {polygon2.getPerimeter()}")
    print(f"Area: {polygon2.getArea()}")
    print(f"Polygon(3):")
    print(f"Perimeter: {polygon3.getPerimeter()}")
    print(f"Area: {polygon3.getArea()}")


main()
# Exercise 7.6


class QuadraticEquation:
    def __init__(self, a, b, c):
        self.__a = a
        self.__b = b
        self.__c = c

    def getA(self):
        return self.__a

    def getB(self):
        return self.__b

    def getC(self):
        return self.__c

    def getDiscriminant(self):
        return (self.__b**2 - 4 * self.__a * self.__c)

    def getRoot1(self):
        if self.getDiscriminant() > 0:
            return ((-self.__b + math.sqrt(self.getDiscriminant())) / (2 * self.__a))
        elif self.getDiscriminant() == 0:
            return (-self.__b / (2 * self.__a))
        else:
            return ("The equation has no roots")

    def getRoot2(self):
        if self.getDiscriminant() > 0:
            return ((-self.__b - math.sqrt(self.getDiscriminant())) / (2 * self.__a))
        elif self.getDiscriminant() == 0:
            return (-self.__b / (2 * self.__a))
        else:
            return ("The equation has no roots")


def main():
    a, b, c = eval(input("Enter a, b, c (seperated by comma): "))
    equation = QuadraticEquation(a, b, c)
    print(
        f"The first root of the equation is: {equation.getRoot1()}")
    print(f"The second root of the equation is: {equation.getRoot2()}")


main()
# Exercise 7.7


class LinearEquation:
    def __init__(self, a, b, c, d, e, f):
        self.__a = a
        self.__b = b
        self.__c = c
        self.__d = d
        self.__e = e
        self.__f = f

    def getA(self):
        return self.__a

    def getB(self):
        return self.__b

    def getC(self):
        return self.__c

    def getD(self):
        return self.__d

    def getE(self):
        return self.__e

    def getF(self):
        return self.__f

    def isSolvable(self):
        return (self.__a * self.__d) - (self.__b * self.__c) != 0

    def getX(self):
        if self.isSolvable():
            return (self.__e * self.__d - self.__b * self.__f) / (self.__a * self.__d - self.__b * self.__c)
        else:
            return "This equation has no solution."

    def getY(self):
        if self.isSolvable():
            return (self.__a * self.__f - self.__e * self.__c) / (self.__a * self.__d - self.__b * self.__c)
        else:
            return "This equation has no solution"


def main():
    a, b, c, d, e, f = eval(
        input("Enter a, b, c, d, e, f (separated b comma): "))
    equation = LinearEquation(a, b, c, d, e, f)
    print(f"x is {equation.getX()}")
    print(f"y is {equation.getY()}")


main()
# Exercise 7.8


class StopWatch:
    def __init__(self):
        self.__startTime = 0
        self.__endTime = 0

    def start(self):
        self.__startTime = time.time()

    def stop(self):
        self.__endTime = time.time()

    def getElapsedTime(self):
        return self.__endTime - self.__startTime


def main():
    sw = StopWatch()
    sw.start()
    total = 0
    for i in range(1, 1000001):
        total += i
    sw.stop()
    print(
        f"The total measure of the execution time of adding numbers from 1 to 1000000 is {total}")
    print(f"The total elapsed time is: {sw.getElapsedTime()}")


main()
# Exercise 7.9
x1, y1, x2, y2 = eval(input("Enter the endpoints of the first line segment: "))
x3, y3, x4, y4 = eval(
    input("Enter the endpoints of the second line segment: "))
a = y1 - y2
b = x2 - x1
c = y3 - y4
d = x4 - x3
e = a * x1 + b * y1
f = c * x3 + d * y3
le = LinearEquation(a, b, c, d, e, f)
if le.isSolvable():
    x = le.getX()
    y = le.getY()
    print(f"The intersecting point is: ({x}, {y}) ")
else:
    print("The two lines are parallel")
# Exercise 7.10


class Time:

    def __init__(self, hour, minute, second):
        self.__hour = hour
        self.__minute = minute
        self.__second = second

    def getHour(self):
        return self.__hour

    def getMinute(self):
        return self.__minute

    def getSecond(self):
        return self.__second

    def setTime(self, elapsedTime):
        self.__second = elapsedTime % 60
        totalMinute = elapsedTime // 60
        self.__minute = totalMinute % 60
        totalHour = totalMinute // 60
        self.__hour = totalHour % 24


def main():
    currentTime = time.time()
    totalSecond = int(currentTime)
    currentSecond = totalSecond % 60
    totalMinute = totalSecond // 60
    currentMinute = totalMinute % 60
    totalHour = totalMinute // 60
    currentHour = totalHour % 24
    print(f"Current Time is {currentHour}:{currentMinute}:{currentSecond}")
    et = Time(currentHour, currentMinute, currentSecond)
    elapsedTime = int(input("Enter the elapsed time: "))
    et.setTime(elapsedTime)
    print(
        f"The hour:minute:second for the elapsed time is {et.getHour()}:{et.getMinute()}:{et.getSecond()}")


main()
