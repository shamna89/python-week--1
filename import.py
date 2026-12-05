>nammade program-il already available aaya code reuse cheyyan aanu import use cheyyunnath.
>it makes programs shorter cleaner and easier to manage

Oru example nokkam.
Ninakku mathematical calculations cheyyanam enn vicharikkuka.
Python-il already math enna module und. Athil mathematical operations cheyyanulla functions und.

>>Why do we use import?
Python-il already available aya modules namukku directly use cheyyan pattilla. A module use cheyyan generally athine import cheyyanam.

Ath use cheyyan:

import math

print(math.sqrt(25))#=5.0

# math module import cheythath kond namuk sqrt() use cheyyan kazhinju.

-------------------------------------------------

Module ennu parayunnath Python code contain cheyyunna oru .py file aanu.
Module means a Python file containing reusable code.

Athil:
- Functions
- Classes
- Variables

example:

>Ivide math.py enna file-il functions create cheythittund.

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

>main.py-il import math use cheyth aa functions access cheyyunnu.

import math

print(math.add(10, 20))#=30
-----------------------------
# A-Normal import:

import math
print(math.sqrt(16))#=4.0
--------------------------------
B. Import specific function

# Oru module-il ninn namuk venda function mathram import cheyyam.

from math import sqrt
print(sqrt(25))#=5.0

# - from math → math module-il ninn.
# - import sqrt → sqrt function import cheyyunnu.
# Ivide math.sqrt() ennu kodukkenda. Direct aayi sqrt() use cheyyam.
--------------------------------------

C. Import with alias

# Alias ennu parayunnath oru module-inu vere oru short name kodukkunnath aanu.

import math as m

print(m.sqrt(36))
# Ivide math-inu pakaram m enna short name use cheyyunnu.
-------------------------------
D. Import everything

from math import *

print(sqrt(49))

# - * → Math module-il available aaya ella functions-um import cheyyunnu.
# For example, sqrt(), ceil(), floor() etc.

Module	   Purpose
math	   Mathematical operations
random	   Random values generate cheyyan
array	   Arrays create cheyyan
datetime   Date and time operations
os	       Operating system-related operations
re	       Regular expressions
json       JSON data handle cheyyan

random module:

import random
print(random.randint(1, 10))

# =7
# Note: Output oro execution-ilum different aakam.

another example:=

import array

numbers = array.array('i', [10, 20, 30, 40])

print(numbers)

>Ivide import array enthinanu?
Python-il array create cheyyanulla array module namuk venam.

>numbers = array.array('i', [10, 20, 30, 40])
Ivide imported array module use cheyth oru integer array create cheyyunnu.

# import cheyyunnath module aanu.ok Aa module-il ulla functions, classes, variables okke namuk use cheyyan kazhiyum.