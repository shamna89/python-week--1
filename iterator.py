ITERATOR

Iterator ennu paranjaal oru collection-il (list, tuple, string etc.) ulla elements oronnayi access
cheyyaan help cheyyunna object aanu.
 oru list-il 5 items undenkil athu oronnayi eduthu tharunnathaanu Iterator.

# eg:

students = ["Anu", "Amal", "Rahul", "Arun"]

my_iterator = iter(students)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))

# =Anu
# Amal
# Rahul
# Arun

ITER

iter() Python-il ulla oru built-in function aanu.
Athayathu, list-ne iterator aakki maattunnu.

my_iterator = iter(numbers)=
# - iter() list-ne iterator aakki maattunnu.
# - Aa iterator my_iterator enna variable-il store cheyyunnu.
# Ippo my_iterator oru Iterator object aanu.


NEXT

next() iterator-il ninnum next element eduthu tharunnu.

# eg:
numbers = [10, 20, 30, 40]

my_iterator = iter(numbers)

print(next(my_iterator)) = 10

# Enthukond 10 kitti?
# Kaaranam iterator-il ninnum first element aanu next() eduthath.
#veendum print call cheydhal(print(next(my_iterator))) 20 kitum veendum print call cheydhal 30 kitum

next() oro thavana call cheyyumbolum next element-lekku move cheyyum.

# eg:now cmplt code nokam
numbers = [10, 20, 30]

my_iterator = iter(numbers)#my_iterator now holds the iterator objec

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
# =10
#  20
#  30

What happens when all elements are finished?

numbers = [10, 20, 30]

x = iter(numbers)

print(next(x))
print(next(x))
print(next(x))
print(next(x))

# =10
# 20
# 30
# StopIteration
 why stopiterarion becs  listil 3 elements ollu  adh kaynjal stopiteration exception raise cheyyum.

# Iterable → Elements contain cheyyunna object.
# Iterator → Elements one by one access cheyyaan help cheyyunna object.
# iter() → Iterator create cheyyunnu.
# # next() → Next element return cheyyunnu.