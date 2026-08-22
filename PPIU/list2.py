import random
# Exersice10.1
scores = list(map(int, input("Enter scores: ").split()))
best = max(scores)

for i, score in enumerate(scores):
    if score >= best - 10:
        grade = 'A'
    elif score >= best - 20:
        grade = 'B'
    elif score >= best - 30:
        grade = 'C'
    elif score >= best - 40:
        grade = 'D'
    else:
        grade = 'F'
    print(f"Student {i} score is {score} and grade is {grade}")
# Exwrsice 10.2

number = list(map(int, input("Enter number: ").split()))
number.reverse()
print("Reversed n umber :", end=" ")
for n in number:
    print(n, end=" ")
print("\n")
# Exersice10.3
def main():
    data = input("Enter integers between 1 and 100: ").split()
    numbers = [int(n) for n in data]

    count = [0] * 101

    for num in numbers:
        if 1 <= num <= 100:
            count[num - 1] += 1

            for i in range(101):
                if count[i] > 0:
                    # Determine if we need "time" or "times"
                    suffix = "time" if count[i] > 1 else "times"
                    print(f"{i + 1} occurs {count[i]} {suffix}")
                    print()
if __name__ == "__main__":
                        main()
# Exersice10.4

your_scores = input("Enter your scores (by spaces): ")
scores = [float(x) for x in your_scores.split()]
average = sum(scores) / len(scores)
above_or_equal = 0
below = 0
for i in scores:
  if i >= average:
    above_or_equal +=1
  else:
    below +=1
print(f"Average: {average}")
print(f"Above or equal: {above_or_equal}")
print(f"Below: {below}")
# Exercise 10.5
s = list(map(int, input("Enter ten numbers: ").split()))

list2 = []

for number in s:
    if number not in list2:
        list2.append(number)

print("The distinct numbers are:", " ", list2)

# Exersice 10.6
import math
NUMBER_OF_PRIME = 50
count = 0
number = 2
primes = []

print("The first 50 prime numbers are: ")

while len(primes) < NUMBER_OF_PRIME:
    isPrime = True
    squareRoot = math.sqrt(number)

    for p in primes:
        if p > squareRoot:
            break
        if number % p == 0:
            isPrime = False
            break

    if isPrime:
        primes.append(number)
        count += 1

        print(format(number, "5d"), end = ' ')
        if count % 10 == 0:
            print()

    number += 1
# Exersice10.7
count = [0] * 10
for _ in range(1000):
    num = random.randint(0 , 9)
    count[num] += 1

for i in range(10):
    print(f"Number {i} occurs {count[i]} time")