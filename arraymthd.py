1. append()

>Definition: append() method is used to add a new element at the end of an array.

eg:-

import array

numbers = array.array('i', [10, 20, 30, 40])

numbers.append(50)

print(numbers)
# =array('i', [10, 20, 30, 40, 50])

2. insert()

>Namuk ishtamulla index position-il value add cheyyan insert() use cheyyam.

import array

numbers = array.array('i', [10, 20, 30, 40])

numbers.insert(1, 15)#array.insert(index, value)

print(numbers)#=array('i', [10, 15, 20, 30, 40])

3. remove()

>Array-il ninn namuk vendaatha value remove cheyyan use cheyyunnu.

import array

numbers = array.array('i', [10, 20, 30, 40])

numbers.remove(20)

print(numbers)#=array('i', [10, 30, 40])

4. pop()

>Array-il ninn element remove cheyyunnu.
Remove cheytha value return cheyyunnu.

import array

numbers = array.array('i', [10, 20, 30, 40])

x = numbers.pop()

print(x)
print(numbers)
#=40
# array('i', [10, 20, 30])

# numbers.pop() execute cheyyumbol last element aaya 40 remove aakum.
# x = numbers.pop() ennu koduthath kond removed value x-il store aakum.

>another eg :-

numbers = array.array('i', [10, 20, 30, 40])
numbers.pop(1)
print(numbers)#=array('i', [10, 30, 40])

#Ivide index 1-il ulla 20 remove aayi.

5. index()

>Oru value array-il evide aanu irikkunnath enn kandupidikkan use cheyyunnu.

import array

numbers = array.array('i', [10, 20, 30, 40])

print(numbers.index(30))#=2
# 30 index 2-il aanu. Athukond output 2 varunnu.

6. count()

# >Oru value array-il ethra thavana undennu kandupidikkan use cheyyunnu.

import array

numbers = array.array('i', [10, 20, 10, 30, 10])

print(numbers.count(10))#=3
# Ivide 10 three times und.
# Athukond count(10) output 3 aanu.

7. reverse()

>Array-il elements irikkunna order opposite aakkan use cheyyunnu.

import array

numbers = array.array('i', [10, 20, 30, 40])

numbers.reverse()

print(numbers)#=array('i', [40, 30, 20, 10])

8. extend()

>Oru array-yile elements mattoru array-yude end-il add cheyyan use cheyyunnu.

import array

a = array.array('i', [10, 20])

b = array.array('i', [30, 40])

a.extend(b)

print(a)#=array('i', [10, 20, 30, 40])
# a.extend(b) execute cheyyumbol b-yile elements a-yude end-il add aakum.

# . Types of Integer values
# Integer values can be:
# - Positive integers: 1, 2, 3, 4, 5
# - Negative integers: -1, -2, -3, -4
# - Zero: 0
# Remember: Integer-il decimal point undaakilla.