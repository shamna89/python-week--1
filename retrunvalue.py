# return value store
def square(number):
    return number * number
answer=square(5)
print(answer)
# output=25(5*5)

# return value directly use
def multiply (a,b):
    return a*b
print(multiply(10,20))

# return lyk methdchaining
def add(a,b):
    return a + b
result = add(20,20)
final_result =result * 2
print(final_result)
# output=80(20+20=40*2=80)

# Function with parameter + return value
def calculate_area(length,width):
    return length * width
area =calculate_area(10,5)
print(area)
# output= 50(10*5)

# student mark
def calculate_total (mark1,mark2,mark3):
    return mark1+mark2+mark3
total = calculate_total(10,10,10)
print(total)
# output=30

# common
def add(a,b):
    return a+b
result = add(10,80)
print(result)