# Name:SUYSENGHOUR
# CSE2026240019
import time
import random
import math

#  Exercise5.1
positives = 0
negatives = 0
count = 0
total_sum = 0

while True:
    try:
        number = int(input("Enter an integer,  the input ends if it is 0: "))
        
        if number == 0:
            break

        if number > 0:
            positives += 1
        else:
            negatives += 1

        total_sum += number
        count += 1

    except ValueError:
        print("Invalid input. Please enter a valid integer.")

if count == 0:
    print("No numbers were entered except 0.")
else:
    average = total_sum / count
    print(f"The number of positives is {positives}")
    print(f"The number of negatives is {negatives}")
    print(f"The total is {total_sum}")
    print(f"The average is {average:.2f}")

#  Exercise5.2
correct = 0
count = 0
questions = 10

startTime = time.time()
while count < questions:
    n1 = random.randint(0, 15)
    n2 = random.randint(0, 15)
    if n1 < n2:
        n1, n2 = n2, n1
    answer = int(input("What is" + str(n1) + "-" + str(n2) + "? "))
    if n1 - n2 == answer:
        print("You are correct")
        correct += 1
    else:
        print("Your answer is wrong.\n", n1, "-", n2, "is", n1 - n2)
    count += 1
endTime = time.time()
totalTime = endTime - startTime
print("Correct count is", correct, "out of", questions,
      "\n Test time is", totalTime, "seconds")

#  Exercise5.3
print(format("Kilograms", "<10s"), format("pounds", ">10s"))
print("")
for kg in range(1,4,2):
    pound = kg * 2.2
    print(format(kg, "<10d"), format(pound, ">10.1f"))
    print(". . .")
    for kg in range(197, 201, 2):
        pound = kg * 2.2
        print(format(kg, "<10d"), format(pound, ">10.1f"))

#  Exercise5.4
print(format("Miles", "<10s"), format("Kilometers", ">10s"))
print()
for miles in range(9,11,1):
    kilo = miles*1.609
    print(format(miles, "<10d"), format(kilo, "10.3f"))

#   Exercise5.5
print(format("Kilogram", "<10s"), format("Pounds", ">10s"),
      format("|", ">5s"), format("Pounds", ">10s"),
      format("Kilogram", ">15s"))
print("")
firstHalfKilo = 1
secondHalfPound = 20
for j in range(100):
    firstHalfPound = firstHalfKilo * 2.2
    secondHalfKilo = secondHalfPound * 0.453592
    print(format(firstHalfKilo, "<10d"), format(firstHalfPound, ">8.2f"),
          format("|", ">7s"), format(secondHalfPound, ">6d"), format(secondHalfKilo, ">17.3f"))
    firstHalfKilo += 2
    secondHalfPound += 5

#  Exercise5.6
print(format("Miles", "<10s"), format("Kilometers", ">10s"), format("|", ">3s"),
      format("Kilometers", ">12s"), format("Miles", ">10s"))
print("")

firstHalfMiles = 1
secondHalfKilometer = 20  

for j in range(10):
    firstHalfKilometer = firstHalfMiles * 1.609
    secondHalfMiles = secondHalfKilometer * 0.621

    print(format(firstHalfMiles, "<10d"),
          format(firstHalfKilometer, ">10.3f"),
          format("|", ">3s"),
          format(secondHalfKilometer, ">12d"),
          format(secondHalfMiles, ">10.3f"))

    firstHalfMiles += 1
    secondHalfKilometer += 5


#  Exercise5.7
import math

print(format("Degree", "<10s"), format("Sin", ">6s"), format("Cos", ">10s"))
print("")

degree = 0

for i in range(37):
    sin_value = math.sin(degree * (math.pi / 180))
    cos_value = math.cos(degree * (math.pi / 180))

    print(format(degree, "<10d"),
          format(sin_value, ">6.4f"),
          format(cos_value, ">10.4f"))

    degree += 10


# Exercise 5.8
print(format("Number", "<10s"), format("Square root", ">12s"))
print("")

number = 0

for k in range(11):
    squareRoot = math.sqrt(number)

    print(format(number, "<10d"),
          format(squareRoot, ">12.4f"))

    number += 2

#  Exercise5.9

year = 0
tuition = 10000

while year < 10:
    year += 1
    tuition *= 1.05

print(f"The tuition fee after 10 years will be ${tuition:.2f}")

totalCost = 0
tempTuition = tuition  

for i in range(4):
    totalCost += tempTuition
    tempTuition *= 1.05 

print(f"The total cost of four years' tuition starting ten years from now will be \n${totalCost:.2f}")


#  Exercise5.10
file = open(r"d:\Chapter5.py\score.txt", "r")
n = int(file.readline())
highestScore = -1
for line in file:
    score = float(line.strip())
    if score > highestScore:
        highestScore = score 
file.close()
print(
    f"The number of students is {n} and the highest score found in the file is: {highestScore:.0f}")

#  Exercise5.11
print("Find the two highest score")
numberOfStudent = int(input("Enter the number of students: "))
highestScore = -1
secondHighest = -1
for i in range(numberOfStudent):
    score = float(input(f"Enter student {i+1}'s score: "))
    if score > highestScore:
        secondHighest = highestScore
        highestScore = score

    elif score > secondHighest and score != highestScore:
        secondHighest = score
print(
    f"The highest score is {highestScore:.0f}, the second highest score is {secondHighest}")

#  Exercise5.12
count = 0
for i in range(100, 1000):
    if i % 5 == 0 and i % 6 == 0:
        print(i, end=" ")  
        count += 1
        if count % 10 == 0: 
            print("")


#  Exercise5.13

count = 0
for i in range(100,200):
    if i % 5 == 0 or i % 6 == 0 and not i % 5 == 0 and i % 6 == 0:
        print("", i , end="")
        count += 1
    if count % 10 == 0:
        print("")


#  Exercise5.14

n = 0
smallest = n
while n ** 2 < 12000:
    n += 1
    smallest = n 
print(smallest)

#  Exercise5.15

n = 1
largest = 0
while n ** 3 < 12000:
    n += 1
    largest = n - 1
print(largest)

#  Exercise5.16

n1 = int(input("Enter first number :"))
n2 = int(input("Enter second number : "))
d = min(n1,n2)
while d > 0:
    if n1 % d == 0 and n2 % d == 0:
        print(f"The GDC is {d}")
        break
    d -= 1

#  Exercise5.17
count = 0
for a in range(32, 127):
    print(f"{chr(a):5}", end='')  
    count += 1
    if count % 10 == 0:  
        print("")


#  Exercise5.18

integer = int(input("Enter an integer:"))
prime = True
factor = 2 
while integer > 1:
    if integer % factor == 0:
        print("", factor, end='')
        integer //= factor
    else:
        factor += 1

# Exercise5.19

row = int(input("Enter the number of rows:"))
for i in range(1, row+1):
    for space in range(1, row-i+1):
        print(end=" ")
    for ascendingNumber in range(i, 0, -1):
        print(ascendingNumber, end="")
    for decendingNumber in range(2, i+1):
        print(decendingNumber, end="")
    print()

# Exercise 5.20

# A
n = 6
for i in range(n , 0,  -1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
 
#B
print()
n = 6 
for i in range(n , 0, -1):
    for j in range(1, i - 1):
        print(j , end=" ")
    print()  

# C
n = 6
for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()
print("\n")
# D
for i in range(0, 6):
    print("  " * i, end="")
    for j in range(1, 7 - i):
        print(j, end=" ")
    print()
  
# 5.21
row = int(input("Enter the number of rows: "))

for a in range(1, row + 1):

    for space in range(1, row - a + 1):
        print(" ", end="")

    for ascendingNumber in range(1, a + 1):
        print(ascendingNumber, end=" ")

    print()  

# Exercise5.22

NUMBER_OF_PRIMES_PER_LINE = 8 
count = 0 
number = 2 

print("The prime numbers between 2 and 1,000 are:")

while number <= 1000:
    
    is_prime = True 
    
    for divisor in range(2, int(number**0.5) + 1):
        if number % divisor == 0:
            is_prime = False 
            break 
    if is_prime:
        count += 1 

        if count % NUMBER_OF_PRIMES_PER_LINE == 0:
           
            print(format(number, "4d"))
        else:
            print(format(number, "4d"), end="")

    number += 1

# Exercise5.23

loan_amount = float(input("Loan Amount: "))
years = int(input("Number of Years: "))
print(f"{'Interest Rate':<15} {'Monthly Payment':<18} {'Total Payment':<15}")
annual_rate = 5.0
while annual_rate <= 8.0:
    monthly_rate = annual_rate / 1200
    number_of_months = years * 12
    monthly_payment = loan_amount * monthly_rate / (1 - 1 / (1 + monthly_rate)**number_of_months)
    total_payment = monthly_payment * number_of_months
    print(f"{annual_rate:<15.3f}% {monthly_payment:<18.2f} {total_payment:<15.2f}")
    annual_rate += 0.125

# Exercise5.24

loan_amount = float(input("Loan Amount: "))
years = int(input("Number of Years: "))
print(f"{'Interest Rate':<15} {'Monthly Payment':<18} {'Total Payment':<15}")
annual_rate = 5.0
while annual_rate <= 8.0:
    monthly_rate = annual_rate / 1200
    n = years * 12
    monthly_payment = loan_amount * monthly_rate / (1 - 1 / (1 + monthly_rate)**n)
    total_payment = monthly_payment * n
    print(f"{annual_rate:<15.3f}% {monthly_payment:<18.2f} {total_payment:<15.2f}")
    annual_rate += 0.125
