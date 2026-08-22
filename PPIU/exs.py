# Name Suy SengHour
# Id cse2026240019
# Email cse2026240019@ppiu.edu.kh
# Exercise 1
print("================================================")
celsius = float(input("Enter a degree in Celsius:"))
fahrenheit = (9 / 5) * celsius + 32
print("")
print(f"Celsius of {celsius} is {fahrenheit} fahreheit")

# Exercise 2
print("==================================================")
radius, length = eval(input("Enter the radius and length of a cylinder:"))
pi = 3.14
area = radius * radius * pi
volume = area * length
print("")
print(f"The area is {area}")
print(f"The volume is {volume}")

# Exercise 3
print("======================================================")
feet = float(input("Enter a value for feet:"))
meter = (feet / 0.305)
print("")
print(f"{feet} feet is {meter} meters")

#  Exercise 4
print("======================================================")
pound = float(input("Enter a value in pounds:"))
Kilogram = (pound * 0.454)
print("")
print(f"{pound} pound is {Kilogram} kilogram")

# Exercise 5
print("======================================================")
subtotal, gratuity_rate = eval(input("Enter the subtotal and a gratuity rate:"))
gratuity = subtotal * gratuity_rate / 100
total = gratuity + subtotal
print(f"The gratuity is {gratuity} and the total is {total}")

# Exercise 6
print("======================================================")
digit = float(input("Enter a number between 0 and 1000:"))
first_digit = digit // 100
second_digit = digit % 10
third_digit = digit // 10
four_digit = third_digit % 10
sum = first_digit + second_digit + first_digit
print(f"The sum of the digit is {sum}")

# Exercise 7
print("======================================================")
minutes = int(input("Enter the number of minutes"))
year = minutes / 60 / 24 / 365
first_day = minutes % year
print(f"{minutes} minutes is approxmately {year} and {first_day} day")

#  Exercise 8
print("======================================================")
water = float(input("Enter the amount of water in kilogram:"))
intitial_temp = float(input("Enter the initial temparature:"))
final_temp = float(input("Enter the final temperature:"))
energy = water * (final_temp - intitial_temp) * 4184
print(f"The energy needed is {energy}")

# Exercise 9
print("======================================================")
temp = float(input("Enter the temperar in fahrenheit between -58 and 41:"))
wind_speed = float(input("Enter the wind speed in miles per hour:"))
wind_chill = 35.74 + (0.6215 * temp) - (35.75 * wind_speed**0.16) + (0.4275 * temp * wind_speed**0.16)
if -58 < temp < 41 and wind_speed > 2:
    print(f"The wind chill index is {wind_chill}")
else:
    print("Invalid input")
    print("")

# Exercise 10
print("======================================================")
speed, acceleration1 = eval(input("Enter speed and acceleration:"))
length = speed**2 / (2*acceleration1)
print(f"The minimun runaway length for this airplene is {length} meters")
print("")

# Exercise 11
print("======================================================")
final_account_vaulue = float(input("Enter final acount value:"))
annual_interest_rate = float(input("Enter annual interest rate in percent:"))
year = float(input("Enter the number of year:"))
monthly_interest_rate = annual_interest_rate / 12
monthly_interest = monthly_interest_rate / 100 
month = year * 12
initialDV = final_account_vaulue / ((1+monthly_interest)**(month))
print(f"Initial deposit value is {initialDV}")
print("")

# Exercise 12
print("======================================================")
print("print the table:")
print("")
print(f"{'a':<6}{'b':<6}{'a ** b '}")
for a in range(1,6):
    b= a +1
print(f"{a:<6}{b:<6}{a**b:<6}")
print("")

# Exercise 13
print("======================================================")
integer = int(input("Enter an integer: "))
first_digit_1 = integer // 1000
additional_digth = integer % 100
additional_digth_2 = integer // 100
second_digit_1 = additional_digth_2 % 10 
third_digit_1 = additional_digth_2 // 10
forth_digit_1 = additional_digth_2 // 10
if 0 < integer < 10000:
    print(f"{first_digit_1} \n{second_digit_1} \n {third_digit_1} \n {forth_digit_1}")
else:
    print("invalid input")
    print("")

# Exercise 14
print("======================================================")
print("Geometry: area of a triangle:")
print("")
x1, y1, x2, y2, x3, y3 = eval(input("Enter three points for a triangle:"))
side1 = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5
side2 = ((x3 - x2)**2 + (y1 - y3)**2) ** 0.5
side3 = ((x1 - x3)**2 + (y1 - y3)**2) ** 0.5
side = (side1 + side2 + side3) / 2
area2 = (side*( side - side1)*(side - side2)*(side - side3)) ** 0.5
print(f"The area of triangle is {area2}")
print("")

# Exercise 15
print("======================================================")
side_1 = float(input("Enter the side:"))
area3 = (3 * (3**0.5)/2) * side_1 **2
print(f"The area of the hexagon is {area3}")
print("")

# Exercise 16      
print("======================================================")
v0, v1, t = eval(input("Enter vo, v1, t:"))
acceleration = (v1 - v0) / t
print(f"The average acceleration is {acceleration}")
print("")

# Exercise 17
print("======================================================")
print("Health application: computer BMI")
print("")
weight_p = float(input("Enter wight in pounds:"))
height_i = float(input("Enter height in inches:"))
weight_kg = weight_p * 0.45359237
height_m = height_i * 0.0254
bmi = weight_kg / (height_m)**2
print(f"BMI is {bmi}")
print("")    