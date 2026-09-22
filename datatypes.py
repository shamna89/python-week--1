name ="shamna"
print(name)
print(type(name))
# output=shamna
# <class 'str'>
# string with def return
def get_name():
    return "Shamnu"
name=get_name()
print(name)

    # //string
name = "Shamnu"
for letter in name:
    print(letter)

age = 20
print(type(age))
# output=<class 'int'>

height = 5.5
print(type(height))
# output=<class 'float'>

is_student = True
print(type(is_student))
# output=<class 'bool'>

# boolean with resturn fuction
def is_adult(age):
    return age>=18
age=20
result=is_adult(age)
print(result)

# >>>>>>>>>>>>
# Integer
age = 20
print(age)

# Float
price = 99.5
print(price)

# String
name = "Shamnu"
print(name)

# Boolean
is_student = True
print(is_student)

# List
fruits = ["apple", "mango", "orange"]
print(fruits)

# Tuple
numbers = (10, 20, 30)
print(numbers)

# Set
unique_numbers = {1, 2, 3}
print(unique_numbers)

# Dictionary
student = {
    "name": "Shamnu",
    "age": 20
}
print(student)