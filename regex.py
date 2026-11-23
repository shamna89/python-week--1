
>>>>>>>"Regular expressions" also known as REGEX
REGEX:

Oru text-il namukku vendiya word, number, character enniva find cheyyan Regex use cheyyam.

# Why do we use Regular Expressions?
# Regex mainly use cheyyunnath:
# 1. Pattern Matching – Text-il specific pattern kandupidikkan.
# 2. Searching – Oru word or number search cheyyan.
# 3. Validation – Email, phone number poleyullava correct format aano enn check cheyyan.
# 4. Replacing – Text-il oru word mattoru word aayi replace cheyyan.
# 5. Extracting – Text-il ninn specific information extract cheyyan.

Python-il Regex use cheyyan re enna module import cheyyanam.

import re
        #   import – Module import cheyyan.
        #   re – Python-ile Regular Expression module aanu  

Important Regex Functions

# Python-il commonly use cheyyunna 5 functions und.

Function	  Meaning
re.search()	  Pattern evideyenkilum undo enn search cheyyum
re.match()	  String-inte beginning-il pattern match cheyyum
re.findall()  Match aakunna ella values-um list aayi return cheyyum
re.sub()	  Matching text replace cheyyum
re.split()	  Pattern base cheyth string split cheyyum



# . 	=Any single character
# ^ 	=Starts with
# $  	=Ends with
# *	    =Zero or more repetitions
# +  	=One or more repetitions
# ?	    =Zero or one
# [0-9]	=Any digit from 0 to 9
# [a-z]	=Small letters
# [A-Z]	=Capital letters
# \d	=Any digit
# \w	=Letters, digits, underscore
# \s	=Whitespace

EXAMPLES:-----------------------------------------
>>># a exmple withre.findall

import re

text = "I have 10 apples and 20 oranges"

result = re.findall("[0-9]+", text)

print(result) #=['10', '20']

# [0-9] means 0 muthal 9 vare ulla digits.
# + means one or more digits.
# findall() ella matching numbers-um kandupidikkum.
# Result list aayi return cheyyum
--------------------
>>>>another exmple:-
import re

text = "Hello PYTHON World"

result = re.findall("[A-Z]", text)

print(result)
# =['H', 'P', 'Y', 'T', 'H', 'O', 'N', 'W']
-------------------------------------------------
>>>exmple with re.search
import re

text = "I love Python programming"

result = re.search("Python", text)

print(result.group())#=python
------------------------------------------------
>>>>Replacing words using re.sub()
import re

text = "I love Java"

result = re.sub("Java", "Python", text)

print(result)#=i love python
---------------------------------------------
>>>>Splitting text using re.split()

import re

text = "Apple,Banana,Orange"

result = re.split(",", text)

print(result) 
    #=['Apple', 'Banana', 'Orange'](re.split() comma base cheyth string split cheyyunnu.)
-----------------------------------------------
# \d → Oru digit match cheyyum.
# \d\d → Randu digits match cheyyum.
# \d+ → One or more continuous digits match cheyyum
[ r"/d" = digits kittan i mean numbers]
 
# >> r"\d" use cheydhtt[\d → Oru digit match cheyyum.]
# eg:-
import re
text = "I have 2 pens, 15 books and 100 rupees"
result = re.findall(r"\d",text)
print(result)
# =['2', '1', '5', '1', '0', '0']
------
#>> r"\d+"=Continuous aayi varunna ella digits-um orumichu kittum.
# eg:-
import re
text = "I have 2 pens, 15 books and 100 rupees"
result = re.findall(r"\d+",text)
print(result)
# =['2', '15', '100']
---------------------------------------
>>>mobile number pattern

import re
text = "call me at 4876543210 or 3967843159"
result = re.findall(r"[6-9]\d{9}", text)
print(result) #=[]( means invalid )bcs both numbers are started with under 6

code explanation:-
[6-9]=First digit 6 muthal 9 vare aayirikkanam.
\d =Athinu shesham 9 digits koodi undaayirikkanam.
{9}=Total 10 digits aayirikkanam

correct code:=
import re
text = "call me at 6876543210 or 1967843159"
result = re.findall(r"[6-9]\d{9}", text)
print(result)
#=['6876543210']
# bcs  first the number 6-9 ullil an start cheyyunadh but the sec num is started with 1 
