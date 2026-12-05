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
# ///////////////////////
    students = []


def add():
    name = input("Enter student name: ")
    mark1 = int(input("Enter mark1: "))
    mark2 = int(input("Enter mark2: "))

    avg = (mark1 + mark2) / 2

    students.append([name, avg])

    print("Student added successfully!\n")


def stud_info():
    print("Student Details:")

    for s in students:
        print("Name:", s[0], "| Average:", s[1])

  
def menu():
    while True:
        print("\n1. Add Student")
        print("2. Show Students")
        print("3. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add()

        elif choice == 2:
            stud_info()

        elif choice == 3:
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again")


menu()

//////////////
#with inbuilt function

mark = [89, 67, 89, 78, 34, 78, 23, 90, 98, 76]

total_students = len(mark)
print("Total students:", total_students)

total_mark = sum(mark)
print("total mark:", total_mark)

average = total_mark / total_students
print("average mark:", average)

highest = max(mark)
lowest = min(mark)

print("Highest mark:", highest)
print("Lowest mark:", lowest)

ascending = sorted(mark)
descending = sorted(mark, reverse=True)

print("mark in ascending order:", ascending)
print("mark in descending order:", descending)

print("Data type of mark:", type(mark))
for m in mark:
    if m >= 80:
        grade = "A+"
    elif m >= 70:
        grade = "A"
    elif m >= 60:
        grade = "B"
    elif m >= 50:
        grade = "C"

# //////////////////////////////////
class Library:
    books = []

    def add_book(self, book, author, stock):
        self.books.append(dict(name=book, author=author, stock=stock))

    def show_all(self):
        for i in self.books:
            print("Book:", i['name'])
            print("Author:", i['author'])
            print("Stock:", i['stock'])
            print ("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _")


class Take_book(Library):
    def __init__(self, book):
        for i in self.books:
            if i['name'] == book:
                i['stock'] -= 1

    def return_book(self, book):
        for i in self.books:
            if i['name'] == book:
                i['stock'] += 1


lib = Library()

lib.add_book("Harry Potter and the Sorcerer's Stone", "J. K. Rowling", 12)
lib.add_book("The Fault in Our Stars", "John Green", 15)
lib.add_book("Catching Fire (The Hunger Games, #2)", "Suzanne Collins", 5)
lib.add_book("Freakonomics", "Stephen J. Dubner, Steven D. Levitt", 7)
lib.add_book("Harry Potter and the Chamber of Secrets (Harry Potter, #2)", "J.K. Rowling", 20)

p1 = Take_book("Harry Potter and the Sorcerer's Stone")
p2 = Take_book("Catching Fire (The Hunger Games, #2)")
p4 = Take_book("Harry Potter and the Sorcerer's Stone")
p1.return_book("Harry Potter and the Sorcerer's Stone")
p3 = Take_book("Catching Fire (The Hunger Games, #2)")
p1 = Take_book("Freakonomics")
p1.return_book("Freakonomics")



lib.show_all()

////////////////////////////

correct_password = "python123"
attempt = 0 #User ethra times wrong password enter cheythu ennu count cheyyan aanu.

while attempt < 3:  #attempt < 3 means attempt 3-il kuravayirikkumbol loop execute cheyyanam.
    password = input("Enter your password")

    if password == correct_password:
        print("Login Successfully")
        break
    else:
        print("Incorrect password! Try again")
        attempt += 1  # (attempt = attempt + 1)Oro wrong password enter cheyyumbol attempt value 1 increase aakum.

else:
    print("Too many attempts! Account locked")
