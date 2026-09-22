# FUNCTION
def greet(name):
    print("Hello", name)
    greet("Shamnu")

    # list with def
    def get_fruits():
        return["apple","mango","orange"]
    fruits=get_fruits()
    print(fruits)
# output=['apple', 'mango', 'orange']

def add(a,b):
    return a+b
result=add(10,20)
print("sum:",result)

# even num with def
def even_numbers(numbers):
    return[num for num in numbers if num %2==0]
numbers=[1,2,3,4,5,6,7,8]
result =even_numbers(numbers)
print(result)

# PARAMTR
def add(a,b):
    print(a+b)
add(20,20)        

# multiple para
def student(name,age,course):
    print("Name:",name)
    print("Age:",age)
    print("Course:",course)
student("shamna",20,"degree")    

# function based program
def square(number):
    return number * number
def cube(number):
    return number * number * number
number=5
print("square:",square(number))
print("cube:",cube(number))
# output=Square: 25(5*5)
#         Cube: 125(5*5*5)