# # # suy senghour
# # # cse 2026240019
# # # Exercise 4.1
# # a, b, c = eval(input("Enter a, b, c : "))
# # data = math.pow(b, 2)-(4 * a * c)
# # if data < 0:
# #     print("The equation has real roots.")
# # if data == 0:
# #     root_3 = -b / (2*a)
# #     print(f"The root is {root_3}")

# # else:
# #     root_data = math.sqrt(data)
# #     root_1 = (-b + root_data) / (2 * a)
# #     root_2 = (-b - root_data) / (2 * a)
# #     print(f"The root are {root_1} and {root_2}")

# # # Exercise 4.2
# # print("Game: add three numbers ")
# # num_1 = random.randint(1, 9)
# # num_2 = random.randint(1, 9)
# # num_3 = random.randint(1, 9)
# # print(f"Enter the sum of these integers {num_1}+{num_2}+{num_3}")
# # if answer == act_answer1:
# #     print("your answer is correct!")
# # else:
# #     print("your answer is inconrrect!")

# # # Exercise 4.3
# # a, b, c, d, e, f = eval(input("Enter a, b, c, d, e, f:"))
# # if a*b-d*c>0 and 0<a*d-b*c:
# #     x = (e*d-b*f)/(a*d-b*c)
# #     y = (a*f-e*c)/(a*d-b*c)
# #     e = a*x+b*y
# #     f = c*x+d*y
# #     print(f"X is {x} and Y is {y}")
# # else:
# #     print("The equation has no solution")

# # # Exercise 4.4
# # num_10 = random.randint(0, 100)
# # num_20 = random.randint(0, 100)
# # act_answer = num_10 + num_20
# # print(f"The sum between:{num_10} + {num_20}")
# # answer = float(input("Enter the answer:"))
# # if answer == act_answer:
# #     print("your answer is correct!")
# # else:
# #     print("your answer is wrong:")

# # # Exercise 4.5
# # current_date = int(input("Enter today`s date:"))
# # elapse = int(input("Enter the number of days elapsed since today:"))
# # total_date = (current_date + elapse) % 7
# # days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
# # print(f"Today`s date is {days[current_date]} and the future day is {days[total_date]}")

# # # Exercise 4.6
# # print("Health application BMI")
# # weight_pounds = float(input("Enter weight in pounds:"))
# # feet = float(input("Enter feet:"))
# # inches = float(input("Enter inches:"))
# # weight_kg = weight_pounds * 0.453592
# # total_feet = feet+(inches/12)
# # meter = total_feet/3.28
# # bmi = weight_kg/(meter**2)
# # print(f"BMi is {bmi}")
# # if bmi < 18.5:
# #     print("You are Underweight")
# # elif bmi<25:
# #     print("You are3 Normal")
# # elif bim < 30:
# #     print("You are Overweight")
# # else:
# #     print("You are Obese")        

# # # Exercise 4.7
# # amount = float(input("Enter an amount for example 11.56:"))
# # remaining_amount = amount*100
# # number_of_one_dollar = remaining_amount//100
# # remaining_amount1 = remaining_amount%100
# # number_of_one_quarter = remaining_amount1//25
# # remaining_amount2 = remaining_amount1%25
# # number_of_one_dime = remaining_amount2//10
# # remaining_amount3 = remaining_amount2%10
# # number_of_one_nickel = remaining_amount3//5
# # remaining_amount4 = remaining_amount3%5
# # number_of_one_penny = remaining_amount4
# # if number_of_one_dollar == 1:
# #     print(f"{number_of_one_dollar} dollar")
# # else:
# #     print(f"{number_of_one_dollar}dollar")
# # if number_of_one_dime == 1:
# #     print(f"{number_of_one_quarter} quarter")
# # else:
# #     print(f"{number_of_one_quarter}quareter") 
# # if number_of_one_dime == 1:
# #     print(f"{number_of_one_dime}dimes")
# # else:
# #     print(f"{number_of_one_dime}dimes")
# # if number_of_one_nickel == 1:
# #     print(f"{number_of_one_nickel}nickel")
# # else:
# #     print(f"{number_of_one_nickel}nickels")
# # if number_of_one_penny == 1:
# #     print(f"{number_of_one_penny}pennys")
# # else:
# #     print(f"{number_of_one_penny}pennies")                           

# # # Exercise 4.8
# # first_integer = int(input("Enter the first integer :"))
# # second_integer = int(input("Enter the second integer :"))
# # third_integer = int(input("Enter the third integer :"))
# # n_list = [first_integer, second_integer, third_integer]
# # n_list.sort()
# # print(f"The displayin increasing order:{n_list[0]}, {n_list[1]}, {n_list[2]}")

# # # Exercise 4.9
# # weight_01, price_01 = eval(input("Enter weight and price for package 1:"))
# # weight_02, price_02 = eval(input("Enter weight and price for package 2:"))
# # profit_1 = price_01/weight_01
# # profit_2 = price_02/weight_02
# # if profit_1<price_02:
# #     print("Package 1 has the better price")
# # else:
# #     print("Package 2 has the better price")

# # # Exercise 4.10.1
# # num_001 = random.randint(0, 1000)
# # num_002 = random.randint(0, 1000)
# # n_list01 = [num_001,num_002] 
# # n_list01.sort(reverse=True)
# # answer = int(input("What is " + str(n_list01[0]) + "-" + str(n_list01[1])+"? Answer:"))
# # if n_list01[0]-n_list01[1] == answer:
# #     print("your answer is correct")
# # else:
# #     right_answer = n_list01[0] - n_list01[1]
# #     print(f"your answer is incorrect, \n{n_list01[0]}-{n_list01[1]}is {right_answer}")

# # # Exercise 4.10.2
# # num_001 = random.randint(0,1000)
# # num_002 = random.randint(0,1000)
# # if num_001 < num_002:
# #     num_002, num_001 = num_001, num_002
# # answer = eval(input("What is " + str(num_001) + "-" + str(num_002) + " ? "))
# # if num_001 - num_002 == answer:
# #     print("Your answer is correct!")
# # else:
# #     print("Your answer is incorrect\n", num_001 , '.', num_002, "is", num_001 - num_002,'.')

# # # Exercise 4.11
# # month = int(input("Enter month(1-12):"))
# # year = int(input("Enter year:"))
# # l_month = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
# # days_in_a_month = [31,28,31,30,31,30,31,31,30,31,30,31]
# # if month == 2 and (year%4 == 0and(year % 100 !=0 or year % 400 == 0)):
# #     print(f"{l_month[1]}{year}has 29 days.")
# # else:
# #     number_of_days = days_in_a_month[month-1]
# #     print(f"{l_month[month-1]}{year}has {number_of_days}day.")

# # # Exercise 4.12
# # integer = int(input("Enter an integer:"))
# # result_5 = integer%5
# # result_6 = integer%6
# # print(f"ls {integer} divisible by 5 and 6? {result_5 == 0 and result_6 == 0}")
# # print(f"ls {integer} divisible by 5 or 6? {result_5 == 0 or result_6 == 0}")
# # print(f"ls {integer} divisible by 5 or 6 but not both? {result_5 == 0 != result_6 == 0}")

# # Exercise 4.13
# status = int(input(
#     "(0-single filer, 1-married jointly,\n" +
#     "2-married separately, 3-head of household)\n" +
#     "Enter the filing status: "))
# income = float(input("Enter the taxable income: "))
# if status == 0:
#     if income <= 8350:
#         tax = income * 0.10
#     elif income <= 33950:
#         tax = (8350 * 0.10) + (income - 8350) * 0.15
#     elif income <= 82250:
#         tax = (8350 * 0.10) + (33950 - 8350) * 0.15 + \
#             (income - 33950) * 0.25
#     elif income <= 171550:
#         tax = (8350 * 0.10) + (33950 - 8350) * 0.15 + \
#             (82250 - 33950) * 0.25 + (income - 82250) * 0.28
#     elif income <= 372950:
#         tax = (8350 * 0.10) + (33950 - 8350) * 0.15 + \
#             (82250 - 33950) * 0.25 + ( 171550 - 82250) * 0.28 + \
#             (income - 171550) * 0.33
#     else :
#         tax = (8350 * 0.10) + (33950 - 8350) * 0.15 + \
#             (82250 - 33950) * 0.25 + ( 171550 - 82250) * 0.28 + \
#             (372950 - 171550) * 0.33 + (income - 372950) * 0.35
# elif status == 1:
#     if income <= 16700:
#         tax = income * 0.10
#     elif income <= 67900:
#         tax = 16700 * 0.10 + (income - 16700) * 0.15
#     elif income <= 137050:
#         tax = 16700 * 0.10 + (67900 - 16700) * 0.15 + \
#             (income - 67900) * 0.25
#     elif income <= 208850:
#         tax = 16700 * 0.10 + (67900 - 16700) * 0.15 + \
#             (137050 - 67900) * 0.25 + (income - 137050) * 0.28
#     elif income <= 372950:
#         tax = 16700 * 0.10 + (67900 - 16700) * 0.15 + \
#             (137050 - 67900) * 0.25 + (208850 - 137050) * 0.28 + \
#             (income - 208850) * 0.33
#     else:
#         tax = 16700 * 0.10 + (67900 - 16700) * 0.15 + \
#             (137050 - 67900) * 0.25 + (208850 - 137050) * 0.28 + \
#             (372950 - 208850) * 0.33 + (income - 372950) * 0.35
# elif status == 2:
#     if income <= 8350:
#         tax = income * 0.10
#     elif income <= 33950:
#         tax = 8350 * 0.10 + (income -8350) * 0.15
#     elif income <= 68525:
#         tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + \
#             (income - 33950) * 0.25
#     elif income <= 104425:
#         tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + \
#             (68525 - 33950) * 0.25 + (income - 68525) * 0.28
#     elif income <= 186475:
#         tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + \
#             (68525 - 33950) * 0.25 + (104425 - 68525) * 0.28 + \
#             (income - 104425) * 0.33
#     else:
#         tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + \
#             (68525 - 33950) * 0.25 + (104425 - 68525) * 0.28 + \
#             (186475 - 104425) * 0.33 + (income - 186475) * 0.35
# elif status == 3:
#     if income <= 11950:
#         tax = income * 0.1
#     elif income <= 45500:
#         tax = 11950 * 0.10 + (income - 11950) * 0.15
#     elif income <= 117450:
#         tax = 11950 * 0.10 + (45500 - 11950) * 0.15 + \
#             (income - 45500) * 0.25
#     elif income <= 190200:
#         tax = 11950 * 0.10 + (45500 - 11950) * 0.15 + \
#             (117450 - 45500) * 0.25 + (income - 117450) * 0.28
#     elif income <= 372950:
#           tax = 11950 * 0.10 + (45500 - 11950) * 0.15 + \
#             (117450 - 45500) * 0.25 + (190200 - 117450) * 0.28 + \
#             (income - 190200) * 0.33
#     else:
#         tax = 11950 * 0.10 + (45500 - 11950) * 0.15 + \
#             (117450 - 45500) * 0.25 + (190200 - 117450) * 0.28 + \
#             (372950 - 190200) * 0.33 + (income - 372950) * 0.35
# else:
#     print("Error: invalid status")
#     sys.exit()
# print("Tax is", format(tax, ".2f"))

# # Exercise 4.14
# print("game : heads or tails")
# bet = int(input("Head(0) or Tail(1) ? =>"))
# outcome = random.randint(0, 1)
# l_outcome = ["head", "tails"]

# if outcome == bet:
#     print(f"Congratulations!you guessed correctly! it was {l_outcome[outcome]}")
# else:
#         print(f"You sadly guessed wrong. it was {l_outcome[outcome]}")

# # Exercise 4.15
# import random
# lottery = random.randint(1,999)
# guess = eval(input("Enter your lottery pick (three digits):"))
# lottery_digit1 = lottery//100
# lottery_digit2 = (lottery // 100)%10
# lottery_digit3 = lottery%10

# guess_digit1 = guess // 100
# guess_digit2 = (guess // 10) % 10
# guess_digit3 = guess % 10

# print(f"The lottery number is {lottery}")

# # Exercise 4.16
# import random
# r_character = random.randint(0, 25)
# alphabet = ["A","B","C","D","E","F","G","H",\
#             "I","J","K","L","M","N","O","P",\
#                 "Q","R","S","T","U","V","W",\
#                     "X","Y","Z"]
# print(F"your random upper-case letter is {alphabet[r_character]}")

# # Exercise 4.17
# shoot = random.randint(0,2)
# choice = int(input("scissor (0), rock (1), paper(2):"))
# game_outcome = ["scissor", "rock", "paper"]
# if choice == shoot:
#     print(f"The computer is {game_outcome[shoot]}, you are {game_outcome[choice]} too. lt is a draw")
# elif(choice == 1 and shoot == 0) or (choice == 0 and shoot == 2) or (choice == 2 and shoot == 1):
#     print(f"The computer is {game_outcome[shoot]}. You are win {game_outcome[choice]}. You lose")

# # Exercise 4.18
# print("Financials: currency exchange")
# exchange_rate = float(input("Enter the exchange rate from dollaras to RMB: "))
# path = int(input("Enter 0 to convert dollars to RMB and 1 vice versa: "))
# if path == 0:
#     dollar = float(input("Enter the dollar amount: "))
#     rmb = dollar * exchange_rate
#     print(f"${dollar} is {rmb} yuan")
# if path == 1:
#     yuan = float(input("Enter the RMB amount: "))
#     ex_dollar = yuan / exchange_rate
#     print(f"{yuan} yuan is $ {ex_dollar:.2f}")

# # Exercise 4.19
# e1,e2,e3 = eval(input("Enter the three edges:"))
# perimeter = e1 + e2 + e3
# if(e1 + e2 > e3) and (e1 + e3 > e2) and (e3 + e2 > e1):
#     print(f"The perimeter is {perimeter}")
# else:
#     print("The input is invalid")

# # Exercise 4.20
# temp = float(input("Enter the temperature in Fahrenheit between -58 and 41:"))
# wind_speed = float(input("Enter the wind speed in miles per hour:"))
# wind_chill = 35.74 + (0.6215*temp)-(35.75*wind_speed**0.16)+(0.4275*temp*wind_speed**0.16)

# if -58 <= temp <=41 and wind_speed>=2:
#     print(f"The win chill index is {wind_chill}")
# else:
#     if not(-58 <= temp <= 41):
#      print("The temperature is invalid")
#     if not(wind_speed >= 2):
#         print("The wind speed is invalid")