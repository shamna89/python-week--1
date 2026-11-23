class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age# >>>class
    
student1 = Student("Aju", 20)
student2 = Student("Rahul", 21)

print(student1.name)
print(student1.age)
# student1.course = "Python" (attribute add)

print(student2.name)
print(student2.age)
# print(student1.course) (attribute add)
# >>obj 
# output =Aju
# 20
# Rahul
# python

class student:
    def __init__(self,name,age):
        self.name=name  # student1.name = "Aju"
        self.age=age
    def indroduce(self):
        print("my name is",self.name)
        print("my age is",self.age)

student1 = student("aju",20)
student2 =student("riya",18)

student1.indroduce()
student2.indroduce()
#  output=
# my name is aju
# my age is 20
# my name is riya
# my age is 18        

# attribute
# change cheyya
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
student1 = Student("Aju", 20)
print(student1.age)
student1.age = 21
print(student1.age)
# output=20
#        21

class student:
    def study(self):
        print("student is studying")

student1 =student()
student1.study()        
# output=Student is studying
# study() call cheythal ee line execute cheyyum.
#  print("Student is studying")

# method+attribute
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def indroduce(self):
        print("my name is",self.name)
        print("iam",self.age,"year old") 
student1=student ("reenu",21)         
student1.indroduce()