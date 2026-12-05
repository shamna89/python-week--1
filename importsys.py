IMPORT SYS:=

Python program run cheyyumbol Python interpreter-umayi interact cheyyanum, system-related information access cheyyanum sys module help cheyyum.

import - Python-il oru module use cheyyan athine import cheyyunnu.
sys - Python interpreter-um system-umayi related aya functions and variables contain cheyyunna module.
sys.version oru function alla. Athoru attribute aanu.

eg:-
import sys

print(sys.version)#=3.12.14 (main, Sep 19 2026, 01:11:14) [GCC 14.2.0]
# Output-il Python version information kaanikkum.
------------------------------------------------------------------
>>>Important functions and attributes of sys module

1. sys.version -Python interpreter-inde version check cheyyan use cheyyunnu.
#aldready written it in upper
sys - Module name.
version - Python version information provide cheyyunna attribute.
-------------------------------------------------------------------------------------------------------------------------------
2. sys.platform-Nammal use cheyyunna operating system platform identify cheyyan use cheyyunnu.
eg:-

import sys

print(sys.platform) #win32
# Other examples:
# - Windows – win32
# - Linux – linux
# - macOS – darwin =output idhellam veram
----------------------------------------------------------------------------------------------------------------------------------
3. sys.exit() - Python program execution stop cheyyan use cheyyunnu.
eg:-

import sys

print("Welcome")

sys.exit() #sys.exit() – Program execution stop cheyyunnu.

print("Hello") -execution stop ayond hello print akilla #Welcome
---------------------------------------------------------------------------------------------------------------------------------------------
4. sys.argv-Python program run cheyyumbol athinte koode additional values kodukkam. Aa values collect cheyyan aanu sys.argv use cheyyunnath.
>>>>>>sys.argv oru list aanu.

Command-line arguments access cheyyan use cheyyunnu.this one imp
>>command-line arguments?=Program run cheyyumbol terminal vazhi program-inu additional values 
pass cheyyunnathaanu command-line arguments.
# eg:-python demo.py Shamnu 25
python → Python interpreter.
demo.py → Python file name.index(0)
Shamnu → First argument.
25 → Second argument.

How does sys.argv work?
code:
import sys

print(sys.argv)
>>>>>>>
after terminalil( python demo.py Shamnu 25) iggne type cheyyuka
>>>>>>>>
then the output #=['demo.py', 'Shamnu', '25']
----------------
>>>>>>Access individual arguments:-

import sys

print(sys.argv[0])
print(sys.argv[1])
print(sys.argv[2])

terminal:-
python demo.py Shamnu 25

output:
demo.py
Shamnu
25
-----------
>>>>>imp:arguments are strings
sys.argv vazhi kittunna values ellam strings aanu.
eg:-
import sys

age = sys.argv[1]

print(age)
print(type(age))

terminal:-python demo.py 25

Output:-
25 #25 number pole thonnummenkilum ath actually string aanu.
<class 'str'>
-----------------
another eg:-
import sys

print(sys.argv[1])

Terminal:
python demo.py Shamnu

Output:
Shamnu
---------------
another:-

import sys

a = int(sys.argv[1])
b = int(sys.argv[2])

print(a + b)

 terminal:
python calculator.py 10 20

 output:30
-----------------
another:-
import sys

age = int(sys.argv[1])

print(age + 10)

Terminal:
python demo.py 20

output: 20+10=30
----------------------------------------------------------------------------------------
5. imp:sys.path its also a list
=Nammal Python-il oru module import cheyyumbol, aa module evide aanu ullathennu kandupidikkan Python search cheyyum.
Python search cheyyunna folder locations aanu sys.path store cheyyunnath.
eg:-
import sys

print(sys.path)
# sys.path → Python modules search cheyyunna locations access cheyyunnu.
# print() → Aa locations display cheyyunnu.

output:-
[
 'D:\\python week1-5',
 'C:\\Users\\acer\\AppData\\Local\\Programs\\Python\\Python313\\python313.zip',
 'C:\\Users\\acer\\AppData\\Local\\Programs\\Python\\Python313\\DLLs',
 'C:\\Users\\acer\\AppData\\Local\\Programs\\Python\\Python313\\Lib'
]
 its not exact output paladhilum diff undavum
-----------
type find cheyan eg:-
import sys

print(type(sys.path))#=<class 'list'>
-------------
sys.path oru list aayathukondu namukku new directory add cheyyan pattum.
eg-
import sys

sys.path.append("D:/myfolder")

print(sys.path)

  - sys.path → Search paths list.
- append() → List-il new item add cheyyunna method.
- "D:/myfolder" → Add cheyyunna folder location.
-------------------------------------------------------------------------------------------------
6. sys.getsizeof()
Python-il variables create cheyyumbol athinu memory avashyam aanu. 
Oru object ethra (memory measure cheyyunna oru unit ahn bytes)bytes memory occupy cheyyunnu ennu ariyan sys.getsizeof() use cheyyam.
simple eg:-

import sys

a = 10 #10 enna integer value variable-il store cheyyunnu.

print(sys.getsizeof(a))# sys.getsizeof(a) → a enna object-inte memory size calculate cheyyunnu.

output=28 #Python implementation and version anusarichu vary cheyyam).
---------------
>>>>>>>>>>>Different data types with getsizeof()
Different data types-inte memory size check cheyyam.

 A.integer

import sys

a = 100

print(sys.getsizeof(a))#28
------------
B.float

import sys

a = 10.5

print(sys.getsizeof(a))#24
----------
C.string
import sys

name = "Python"

print(sys.getsizeof(name))#55
------------------
D.list

import sys

numbers = [10, 20, 30]

print(sys.getsizeof(numbers))#88
# : Ithu example output mathram aanu. Exact
#  values Python version, implementation, platform ennivaye depend cheyyum.

# direct object-inte size aanu return cheyyunnath. Object-inullil refer
#  cheyyunna other objects-inte complete memory usage automatically calculate cheyyilla.