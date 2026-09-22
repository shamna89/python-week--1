num = 7 

if num <1 :
    ("not a prime number")
else :
    for i in range(2,num):

        if num % i == 0:
            print("not a prime")
            break
    else:
       print("prime number")


# /////# reversing without uisng reverse
numbers=[10,20,30,40,50]
result=[]
for i in range(len(numbers)-1,-1,-1):
    result.append(numbers[i])
print(result)
    # output=[50, 40, 30, 20, 10]

# /////matchcase
day = int(input("enter a number (1-7):"))
match day:
    case 1:
        print("monday")
    case 2:
        print("tuesady")
    case 3:
        print("wednesdsay")  
    case _:
        print("invallis")          

# ////set
numbers=[1,1,2,3,2,4,3,2,1]
unique_numbers=set(numbers)
print(unique_numbers)

# ////7
student = {
    "name": "Aju",
    "age": 20,
    "course": "Python"
}
for key,value in student.items():
    print(key,":",value)
#  output=name : Aju
# age : 20
# course : Python

#  /////9
text="mommy"
reverse_text=text[::-1]
print(reverse_text)   

# /////10
number=5
if number > 0:
     print("positive")
elif number < 0:
    print("negative")
else:
    print("zero")         

#  /////12
numbers =[2,3,4,5,6]
square = list(map(lambda num:num*num,numbers))
print(square)

# ///15
try:
    num1=10
    num2=0

    result=num1/num2

except ZeroDivisionError:
    print("cannot divided by zero")
else:
    print("result:",result)
finally:
    ("program execution finished")           

# ////20
def squares(n):
    for i in range(1,n+1):
        yield i*i
for square in squares(5): 
    print(square)   
# output= 1,4,9,16,25

# ////24
sentences=input("enter a sentence")
words=sentences.split()
words.sort()
print("Words in alphabetic order:")
for word in words:
    print(word)

# /////
numbers=[1,2,3,4,5]
squares ={num:num*num for num  in numbers}
print(squares)
# output={1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# ////dictionary merge
dic1={"name":"aju","age":12}, 
dic2={"city":"kannur","course":"dgeree"}
dic1.update (dic2)
print(dic1)
# output={'name': 'aju', 'age': 12, 'city': 'kannur', 'course': 'dgeree'}
