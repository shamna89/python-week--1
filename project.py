#dressing shop bill

rent=int(input("Enter your flat rent:"))
dress_coast=int(input("Enter your dress coast:"))
Electricity_bill=int(input("Enter the total of electricity spend:3"))
charge_per_unit=int(input("Enter thr charge per unit:"))
workers=int(input("Enter the number of workers:"))

total_bill=Electricity_bill * charge_per_unit
output=(dress_coast + rent+ total_bill) // workers

print("each workers salary: ",output)

#///////////////

from turtle import *

speed(0)
bgcolor('black')

colors = ['orange', 'white']

hideturtle()

for i in range(122):
    goto(0, 0)
    color(colors[i % 2])
    forward(130)
    left(3)
    circle(40)
    forward(130)
    right(180)

done()

# //////////////////

num1=int(input("enter first number:"))
num2=int(input("enter second number:"))

print("addition:",num1 + num2)
print("substraction:",num1 - num2)
print("multiplication:",num1 * num2)
print("divide:",num1 / num2)
# ////////////
for i in range(6,0,-1):
    print("*" *i)