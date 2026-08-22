import math
import time

# Exercise7.1
class rectangle:
    def __init__(self, width=1,height=2):
        self.width = width
        self.heigth = height
    def getArea(self):
        return self.width * self.heigth
    def getPerimeter(self):
        return 2 * (self.width + self.heigth)
    def setWidthHeigth(self, width, heigth):
        self.width = width
        self.heigth = heigth

def main():
    rectangle1 = rectangle(4, 30)
    rectangle2 = rectangle(3.5, 35.7)
    print("Rectangle 1:\n\
        width: ", rectangle1.width, "\n\
        heigth: ", rectangle1.heigth, "\n\
        area: ", rectangle1.getArea(), "\n\
        perimeter: ", rectangle1.getPerimeter())
    print("Rectangle 2:\n\
        width: ", rectangle2.width, "\n\
        height: ", rectangle2.heigth, "\n\
        area: ", round(rectangle2.getArea(), 2), "\n\
        perimeter: ", rectangle2.getPerimeter())
    
main()

# Exercise7.2
class stock:
    def __init__(self, symbol, name, previousClosingPrice, currentPrice):
        self.__symbol = symbol
        self.__name = name
        self.__previousClosingPrice = previousClosingPrice
        self.currentPrice = currentPrice
    def getSymbol(self):
        return self.__symbol
    def getName(self):
        return self.__name
    def getPreviousClosingPrice(self):
        return self.__previousClosingPrice
    def getChanggePercent(self):
        return((self.__currentPrice - self.__previousClosingPrice) / self.__previousClosingPrice) * 100
    def getCurrentPrice(self):
        return self.__currentPrice
    def setPreviousingPrice(self, price):
        self.__previousClosingPrice = price
    def setCurrentPrice(self, price):
        self.__currentPrice = price

intelStock = stock("INTC", "Intel", 20.5, 20.35)
print("The price-change percentage is : ", intelStock.getChanggePercent(), "%")

# Exercise7.3
class Account:
    def __init__(self):
        self.__id