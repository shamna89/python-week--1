# //even numbers with forloop
for i in range(1,11):
    if i %2==0:
        print(i)

# //print positive
numbers = [10, -5, 20, -8, 15]
for number in numbers:
    if number >0:
        print(number)

# //pass or fail
marks = [75, 32, 55, 20, 90]
for mark in marks:
    if mark >=40:
        print("pass")
    else:
       print ("fail")

# //even or odd
numbers = [10, 15, 22, 31, 40]
for number in numbers:
    if number %2==0:
        print("even")
    else :print("odd")    


# //find largest
numbers = [10, 25, 7, 40, 18]
largest = numbers[0]
for number in numbers:                              
    if number > largest:
        largest=number
print(largest)        

# //find sum
total =0 
for i in range(1,11):
    total = total + i
print(total)    

# //sum of even no.
total=0
for i in range(1,11):
    if i %2 ==0:
        total= total +i
print(total)        

# //arithmetic
for i in range(1,11):
  print(5*i)

# //count even numbers
numbers = [10, 15, 22, 31, 40, 55]
count=0
for number in numbers:
    if number %2==0:
        count = count + 1
print(count)        

# ///Positive, Negative, Zero
numbers = [10, -5, 0, 20, -8]
for number in numbers:
    if number>0:
        print(number,"positive")
    elif number<0:
        print(number,"negative")
    else:(number,"zero")        

# //whileloop print 5
i=1
while i<=5:
   print(i)
   i +=1  

   i=5 
while i>=1:
    print(i)
    i -= 1
 
# ////
correct_password ="1234"
for i in range(3):
    password =input("Enter password:   ")

    if password == correct_password:
        print("login sucessful")
        break
    else:
        print("wrong password")    