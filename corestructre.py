# list progrm
marks = [80, 65, 90, 75, 85]

total=sum (marks)
highest=max(marks)
lowest=min(marks)

print("marks:",marks)
print("total:",total)
print("highest:",highest)
print("lowest:",lowest)

# tuple program
student = ("shamna",20,"degree")
print("name:",student[0])
print("age:",student[1])
print("cource:",student[2])

# Set Program
numbers=[1,2,1,3,2,6,7,6]
unique_numbers=set(numbers)
print(unique_numbers)

# Dictionary + Condition
student={
    "name":"shamna",
    "mark":70
}
if student ["mark"]>=40:
    (student ["name"],"is pass")
else: 
    (student["name"],"fail" )
# output=shamna is pass

# all data structure combined
students = ["Aju", "Rahul", "Anu", "Aju"]
marks = (80, 65, 90, 80)
subjects = {"Python", "HTML", "CSS", "Python"}
student = {
    "name": "Aju",
    "age": 20,
    "course": "Python"
}
print("Students:", students)
print("Marks:", marks)
print("Subjects:", subjects)
print("Student Details:", student)
# ouput=Students: ['Aju', 'Rahul', 'Anu', 'Aju']
# Marks: (80, 65, 90, 80)
# Subjects: {'Python', 'HTML', 'CSS'}
# Student Details: {'name': 'Aju', 'age': 20, 'course': 'Python'}

# normal even num
def even_numbers(numbers):
    result = []
    for num in numbers:
        if num % 2 == 0:
            result.append(num)
    return result
numbers = [1, 2, 3, 4, 5, 6]
result = even_numbers(numbers)
print(result)

for i in range(5):
    print("hello")
# output=
# hello
# hello
# hello
# hello
# hello

# reverse
numbers = [10, 20, 30, 40, 50]
numbers.reverse()
print(numbers)