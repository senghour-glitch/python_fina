x=30
y=20
if x>=y:
    print("X bigger y")
# 2
a=50
b=50
if a>b:
    print("A is greater thean B")
else :
    print("B greater than A")
# 3
score1=float(input("Input score1 ="))
score2=float(input("Input score2 ="))
score3=float(input("Input score3 ="))
total=score1+score2+score3
average=total/3
print(f"Total:{total}")
print(f"Average:{average:.2f}")
if average>=90:
    print('Grade A')
elif average>=80:
    print('Grade B')
elif average>=70:
    print('Grade C')
elif average>=60:
    print('Grade D')
elif average>=60:
    print('Grade E')
else:
    print('Grade F')