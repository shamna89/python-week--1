numbers=[i for i in range(1,6)]
print(numbers)
# [1, 2, 3, 4, 5]

numbers= [ i * 2  for i in range(1,6)]
print(numbers)
# output=[2, 4, 6, 8, 10]
# 3 × 2 = 6

numbers =[10,20,30,40,50]
double =[number * 2 for number in numbers]
print (double)
# output=[20, 40, 60, 80, 100]

# //even numbers
numbers =[i for i in range(1,6)if i %2==0]
print(numbers)
# ///
numbers = [10, -5, 20, -8, 15]
print(numbers)

# even number&multiply
numbers =[1,2,3,4,5,6]
result=[number ** 2 for number in numbers if number %2==0]
print(result)
# output=[4, 16, 36]

names = ["anu", "amal", "rahul"]
upper_names = [name.upper() for name in names]
print(upper_names)
# output=['ANU', 'AMAL', 'RAHUL']


names = ["anu", "amal", "rahul", "shamnu"]
result = [name for name in names if len(name) > 4]
print(result)
# Output=['rahul', 'shamnu']
