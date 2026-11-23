square:lambda number:number*number
print (square(5))
# output=25(5*5)

double = lambda x:x*2
print(double(5))

add= lambda a,b:a+b
print(add(10,20))

cube=lambda x:x*x*x
print(cube(3))

# Lambda with condition
check=lambda x: "even" if x %2 == 0 else"odd" 
print(check(10))
print(check(21))
# output=even
#        odd

# Lambda with strings
get_length = lambda name: len(name)
print(get_length("shamna"))
# output=6

# lambda with map
numbers=[1,2,3,4,5,6]
result =list(map( lambda x: x * 2,numbers))
print(result)

# lambda with filter
numbers=[1,2,3,4,5,6]
result =list(filter(lambda x : x %2==0,numbers))
print(result)
# output=[2, 4, 6]

# lambda with sort
students=[
    ("aju",50),
    ("minnu",70),
    ("ammu",60)
]
result=sorted(students,key=lambda students:students[1])
print(result)
# output=[('aju', 50), ('ammu', 60), ('minnu', 70)]
