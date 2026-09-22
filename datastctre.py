# LIST
fruits = ["apple", "banana", "mango"]
fruits[1] = "orange"
print(fruits)

# ///
a = [10, 20]
b = [30, 40]
result = a + b
print(result)
# Output:[10, 20, 30, 40]

# //adding
fruits=["apple","mango"]
fruits.append("berry")
print(fruits)
# output=['apple', 'mango', 'berry']

fruits = ["apple", "banana", "mango"]
fruits.remove("banana")
print(fruits)
# output=['apple', 'mango']

    # // loop with list
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(fruit)        

# //remove akan
fruits = ["apple", "banana", "mango"]
fruits.pop(1)
print(fruits)
# output=['apple', 'mango']

# //listil undo nokum 
fruits = ["apple", "banana", "mango"]
print("berry" in fruits)
# output=False

# TUPLE
# //tuple loop
colors = ("red", "green", "blue")
for color in colors:
    print(color)
# output=red,green,blue
# ///
fruits = ("apple", "banana", "orange")
print(fruits[0])
print(fruits[1])

#SET
numbers = {10, 20, 20, 30, 30}
print(numbers)
# ouput={10, 20, 30}

# //adding numbers
numbers={10,20,30,40}
numbers.add("50")
print(numbers)
# output={40, 10, 20, 30}

numbers = {10, 20, 30}
numbers.remove(20)
print(numbers)
# Output={10, 30}

# removing duplicate
names = ["Aju", "Rahul", "Aju", "Anu", "Rahul"]
unique_names = set(names)
print(unique_names)
# output={'Aju', 'Anu', 'Rahul'}


# ///DICTIONARY
# value accessing
student ={
    "name":"shamna",
    "age":21,
    "mark":30
}
print(student["name"])
# output=shamna

# value changing
student={
    "name":"shamna",
    "age":23
}
student["age"]=18
print(student)
# output={'name': 'shamna', 'age': 18}

# adding value
student ={
    "name":"shamna",
    "age":34,
}
student["mark"]=80
print(student)
# output={'name': 'shamna', 'age': 34, 'mark': 80}

# deleting
student = {
    "name": "Shamnu",
    "age": 21,
    "mark": 85
}
del student["age"]
print(student)

# loop printing key
student = {
    "name": "Shamnu",
    "age": 21,
    "mark": 85
}
for key in student:
    print(key)
#  output=
# name
# age
# mark   

# looping printing values
student = {
    "name": "Shamnu",
    "age": 21,
    "mark": 85
}
for values in student.values():
    print(values)
# output=
# Shamnu
# 21
# 85  
#   
# want both=
for key, value in student.items():
    print(key, value)

    # //find length
    numbers = (10,20,30,40,50)
    print(len(numbers))
    # output=5