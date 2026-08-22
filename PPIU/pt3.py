# Exersice6.1
def getPentagonalNumber(n):
    return n * (3 * n - 1) // 2

def main():
    TOTAL_NUMBERS = 100
    NUMBERS_PER_LINE = 10
    
    print("The first 100 pentagonal numbers are:\n")
    
    for i in range(1, TOTAL_NUMBERS + 1):
        number = getPentagonalNumber(i)
        print(f"{number:7}", end="")
        if i % NUMBERS_PER_LINE == 0:
            print()
if __name__ == "__main__":
    main()
# Exersice6.2
def sumDigits(n):
    total_sum = 0
    n = abs(n)
    
    while n > 0:
        digit = n % 10
        total_sum += digit
        n //= 10
    return total_sum
def main():
    value = int(input("Enter an integer: "))
    print(f"The sum of the digits in {value} is {sumDigits(value)}")

if __name__ == "__main__":
    main()
# Exersice6.3
def reverse(number):
    reversed_num = 0
    temp_n = abs(number)
    
    while temp_n > 0:
        remainder = temp_n % 10
        reversed_num = (reversed_num * 10) + remainder
        temp_n //= 10
        
    return reversed_num if number >= 0 else -reversed_num

def isPalindrome(number):
    return number == reverse(number)
def main():
    num = int(input("Enter an integer to check for palindrome: "))
    if isPalindrome(num):
        print(f"{num} is a palindrome.")
    else:
        print(f"{num} is not a palindrome.")

if __name__ == "__main__":
    main()
# Exersice6.4
def reverse(number):
    if number == 0:
        print(0)
        return

    if number < 0:
        print("-", end="")
        number = abs(number)

    while number > 0:
        digit = number % 10
        print(digit, end="")
        number //= 10
    print() 

def main():
    val = int(input("Enter an integer to display reversed: "))
    print("The reversal is: ", end="")
    reverse(val)

if __name__ == "__main__":
    main()
# Exersice6.5
def displaySortednumber(num1, num2, num3):
    if num1 > num2:
        num1 , num2 = num2 , num1
    if num2 > num3:
        num2 , num3 = num3 , num2
    if num1 > num2:
        num1 , num2 = num2 , num1
    print(f"The sorted numbers are {num1} {num2} {num3}")
def main():
   
      n1,n2,n3 = eval(input("Input number n1 n2 n3 :"))
      displaySortednumber(n1,n2,n3)

if __name__=="__main__":
    main()
# Exersice6.6
def displayPattern(n):
    max_width = len(str(n)) + 1
    
    for row in range(1, n + 1):

        padding = " " * (max_width * (n - row))
        print(padding, end="")
        
        for num in range(row, 0, -1):
            print(f"{num:>{max_width}}", end="")
        
        print()

def main():
    n = int(input("Enter the number of lines for the pattern: "))
    displayPattern(n)

if __name__ == "__main__":
    main()
# Exersice6.7
def futureInvestmentValue(investmentAmount, monthlyInterestRate, years):
    return investmentAmount * (1 + monthlyInterestRate) ** (years * 12)

def main():
    amount = float(input("The amount invested: "))
    annual_rate = float(input("Annual interest rate (e.g., 9 for 9%): "))

    monthly_rate = (annual_rate / 100) / 12
    
    print("\nYears    Future Value")
    for year in range(1, 31):
        value = futureInvestmentValue(amount, monthly_rate, year)
        print(f"{year:<8} {value:>12.2f}")

if __name__ == "__main__":
    main()
# Exersice6.8
def celsiusToFahrenheit(celsius):
    return (9 / 5) * celsius + 32

def fahrenheitToCelsius(fahrenheit):
    return (5 / 9) * (fahrenheit - 32)

def main():
    print(f"{'Celsius':<10}{'Fahrenheit':<15}|   {'Fahrenheit':<15}{'Celsius':<10}")
    print("-" * 55)
    
    c = 40.0
    f = 120.0
    
    for i in range(10):
        c_to_f = celsiusToFahrenheit(c)
        f_to_c = fahrenheitToCelsius(f)
        
        print(f"{c:<10.1f}{c_to_f:<15.1f}|   {f:<15.1f}{f_to_c:<10.2f}")
        
        c -= 1.0
        f -= 10.0

if __name__ == "__main__":
    main()
# Exersice6.9
def footToMeter(foot):
    return 0.305 * foot

def meterToFoot(meter):
    return meter / 0.305

def main():
    print(f"{'Feet':<10}{'Meters':<10}|   {'Meters':<10}{'Feet':<10}")
    print("-" * 45)

    f_val = 1.0
    m_val = 20.0
    
    for i in range(10):
        m_res = footToMeter(f_val)
        f_res = meterToFoot(m_val)
        
        print(f"{f_val:<10.1f}{m_res:<10.3f}|   {m_val:<10.1f}{f_res:<10.3f}")
        
        f_val += 1.0 
        m_val += 6.0 

if __name__ == "__main__":
    main()
# Exersice6.10
def isPrime(number):
    if number < 2:
        return False
    # Check divisors from 2 up to the square root of the number
    for divisor in range(2, int(number**0.5) + 1):
        if number % divisor == 0:
            return False
    return True

def main():
    count = 0
    for i in range(2, 10000):
        if isPrime(i):
            count += 1
    
    print(f"The number of prime numbers less than 10,000 is: {count}")

main()
# Exersice6.11
def computeCommission(salesAmount):
    if salesAmount <= 5000:
        balance = salesAmount * 0.08
    elif salesAmount <= 10000:
        balance = (5000 * 0.08) + (salesAmount - 5000) * 0.10
    else:
        balance = (5000 * 0.08) + (5000 * 0.10) + (salesAmount - 10000) * 0.12
    return balance

# Test Program
print(f"{'Sales Amount':<15}{'Commission':<10}")
for sales in range(10000, 100001, 5000):
    print(f"{sales:<15}{computeCommission(sales):<10.1f}")
# Exersice6.12
def printChars(ch1, ch2, numberPerLine):
    count = 0
    for i in range(ord(ch1), ord(ch2) + 1):
        print(chr(i), end=" ")
        count += 1
        
        if count % numberPerLine == 0:
            print() 

printChars('1', 'Z', 10)
# Exersice6.13
def m(i):
    total = 0
    for n in range(1, i + 1):
        total += n / (n + 1)
    return total

print(f"{'i':<10}{'m(i)':<10}")
for i in [1, 2, 19, 20]:
    print(f"{i:<10}{m(i):<10.4f}")
# Exersice6.14
def m(i):
    summation = 0
    for n in range(1, i + 1):
        numerator = (-1)**(n + 1)
        denominator = 2 * n - 1
        summation += numerator / denominator
    return 4 * summation

print(f"{'i':<10}{'m(i)':<10}")
for i in range(1, 902, 100):
    print(f"{i:<10}{m(i):<10.4f}")
# Exersice6.15
def computeTax(status, taxableIncome):

    if taxableIncome <= 50000:
        return taxableIncome * 0.15
    else:
        return (50000 * 0.15) + (taxableIncome - 50000) * 0.25

print(f"{'Taxable':<10}{'Single':<10}{'Married':<10}{'Married':<10}{'Head of'}")
print(f"{'Income':<10}{'':<10}{'Joint':<10}{'Separate':<10}{'a House'}")
print("-" * 55)

for income in range(50000, 60050, 50):
    s0 = computeTax(0, income)
    s1 = computeTax(1, income)
    s2 = computeTax(2, income)
    s3 = computeTax(3, income)
    
    print(f"{income:<10}{s0:<10.2f}{s1:<10.2f}{s2:<10.2f}{s3:<10.2f}")
# Exersice6.16
def isLeapYear(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def numberOfDaysInAYear(year):
    return 366 if isLeapYear(year) else 365

for year in range(2010, 2021):
    print(f"{year} has {numberOfDaysInAYear(year)} days")
# Exersice6.17
import math

def isValid(side1, side2, side3):
    return (side1 + side2 > side3) and \
           (side1 + side3 > side2) and \
           (side2 + side3 > side1)

def area(side1, side2, side3):
    s = (side1 + side2 + side3) / 2
    return math.sqrt(s * (s - side1) * (s - side2) * (s - side3))

s1, s2, s3 = eval(input("Enter three sides in double: "))
if isValid(s1, s2, s3):
    print(f"The area of the triangle is {area(s1, s2, s3)}")
else:
    print("Input is invalid")
# Exersice6.18
import random

def printMatrix(n):
    for row in range(n):
        for col in range(n):
            print(random.randint(0, 1), end=" ")
        print()

n = int(input("Enter n: "))
printMatrix(n)
# Exersice6.19
def leftOfTheLine(x0, y0, x1, y1, x2, y2):

    res = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
    return res > 0

def onTheSameLine(x0, y0, x1, y1, x2, y2):
    res = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
    return res == 0

def onTheLineSegment(x0, y0, x1, y1, x2, y2):

    on_line = onTheSameLine(x0, y0, x1, y1, x2, y2)
    within_bounds = min(x0, x1) <= x2 <= max(x0, x1) and min(y0, y1) <= y2 <= max(y0, y1)
    return on_line and within_bounds
# Exersice6.20
import math

def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def main():

    x1, y1, x2, y2, x3, y3 = eval(input("Enter six coordinates of three points: "))

    a = distance(x2, y2, x3, y3)
    b = distance(x1, y1, x3, y3)
    c = distance(x1, y1, x2, y2)

    A = math.degrees(math.acos((a * a - b * b - c * c) / (-2 * b * c)))
    B = math.degrees(math.acos((b * b - a * a - c * c) / (-2 * a * c)))
    C = math.degrees(math.acos((c * c - b * b - a * a) / (-2 * a * b)))

    print(f"The three angles are {round(A, 2)} {round(B, 2)} {round(C, 2)}")

main()
# Exersice6.21
def sqrt(n):

    lastGuess = 1
    nextGuess = (lastGuess + (n / lastGuess)) / 2

    while abs(nextGuess - lastGuess) > 0.0001:
        lastGuess = nextGuess
        nextGuess = (lastGuess + (n / lastGuess)) / 2
        
    return nextGuess

num = float(input("Enter a number to find its square root: "))
print(f"The approximate square root is: {sqrt(num):.4f}")
# Exersice6.22
import time

def isLeapYear(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def getDaysInMonth(month, year):
    if month in [1, 3, 5, 7, 8, 10, 12]: return 31
    if month in [4, 6, 9, 11]: return 30
    return 29 if isLeapYear(year) else 28

def main():
    currentTime = int(time.time())

    seconds = currentTime % 60
    totalMinutes = currentTime // 60
    minutes = totalMinutes % 60
    totalHours = totalMinutes // 60
    hours = totalHours % 24

    totalDays = totalHours // 24
    currentYear = 1970
    while totalDays >= (366 if isLeapYear(currentYear) else 365):
        totalDays -= (366 if isLeapYear(currentYear) else 365)
        currentYear += 1
        
    currentMonth = 1
    while totalDays >= getDaysInMonth(currentMonth, currentYear):
        totalDays -= getDaysInMonth(currentMonth, currentYear)
        currentMonth += 1
        
    print(f"Current date and time is {currentMonth}/{totalDays + 1}/{currentYear} {hours}:{minutes}:{seconds}")

main()
# Exersice6.23
def convertMillis(millis):
    total_seconds = millis // 1000
    
    seconds = total_seconds % 60
    total_minutes = total_seconds // 60
    
    minutes = total_minutes % 60
    hours = total_minutes // 60
    
    return f"{hours}:{minutes}:{seconds}"

print(convertMillis(5500))      # Expected 0:0:5
print(convertMillis(100000))    # Expected 0:1:40
print(convertMillis(555550000)) # Expected 154:19:10
# Exersice6.24
def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def main():
    count = 0
    num = 2
    while count < 100:
        if is_prime(num) and is_palindrome(num):
            print(f"{num:7}", end="")
            count += 1
            if count % 10 == 0:
                print()
        num += 1

main()
# Exersice6.25
def isPrime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def isPalindrome(n):
    return str(n) == str(n)[::-1]

def main():
    count = 0
    num = 2
    while count < 100:
        reversed_num = int(str(num)[::-1])
        if isPrime(num) and not isPalindrome(num) and isPrime(reversed_num):
            print(f"{num:5}", end=" ")
            count += 1
            if count % 10 == 0:
                print()
        num += 1

main()