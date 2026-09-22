# TRY
print("program started")

try:
    num1=10
    num2=0
    result=num1/num2
except ZeroDivisionError:
    print("cannot divided by zero")
print ("program cmplted")    
# output=program started
# cannot divided by zero
# program cmplted (error vnnpo handle cheydhu)

# /////
try:
    print("1")
    print("2")
    print(10 / 0)
    print("4")
    print("5")

except ZeroDivisionError:
    print("Error handled")
# output=1
# 2
# Error handled

# EXCEPT
try:
    result=10/0
except:
    print("something went wrong")
    # output=Something went wrong    

# ////
    num = 10
try:
    result = num / 0
except:
    print("Cannot divide by zero")
print("Done")
# output=Cannot divide by zero
#        Done(eror handle aki)

# ////
try:
    num1=int(input("enter first number:"))
    num2=int(input("enter second number:"))

    result=num1*num2
    print ("Result:",result)

except ValueError:
    print("please print number only")
except ZeroDivisionError:
    print("cannot divided by zero")        
finally:
    print("Program execution completed")
    # /////
try:
    print("Hello")

except:
    print("Error")

finally:
    print("Finally executed")