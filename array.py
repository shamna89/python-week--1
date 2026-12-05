An Array is a data structure used to store multiple values in a single variable.

# Why do we use Arrays?
# Arrays use cheyyunnath:
# 1. Multiple values store cheyyan.
# 2. Data easy ayi organize cheyyan.
# 3. Index use cheyth values access cheyyan.
# 4. Loops use cheyth multiple values process cheyyan.

>>How to access Array elements?=
Array-il oro value-inum oru index number und.
Index always starts from 0.

Example:

numbers = [10, 20, 30, 40, 50]

print(numbers[0])
print(numbers[1])
print(numbers[2]) #=10,20,30

>>Array using Loop
Loop use cheyth array-il ulla ella values print cheyyam.

eg:
numbers = [10, 20, 30, 40, 50]

for i in numbers:
    print(i)#=10 20 30 40 50

>>Array vs List in Python

=List	                               =Array
Different data types store cheyyam	   Usually same data type values store cheyyum
Built-in data structure aanu	       array module import cheyyanam
More flexible aanu	                   More type-specific aanu

>>List example:

my_list = [10, "Hello", 20.5]

# 10 → Integer (whole number)
# "Hello" → String (text)
# 20.5 → Float (decimal number)

Python List-il different data types orumich store cheyyan pattum

my_list = [10, "Hello", 20.5]

print(my_list[0])
print(my_list[1])
print(my_list[2])

# =10
# Hello
# 20.5

>>Array example:

import array
numbers = array.array('i', [10, 20, 30, 40])
print(numbers)
#  'i' means integer.
# Athayathu array-il integer values aanu store cheyyunnath.
# =array('i', [10, 20, 30, 40])

'i'	=Integer
'f'	=Float
'd'	=Double precision float