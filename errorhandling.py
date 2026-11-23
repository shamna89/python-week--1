Nammal oru Python program run cheyyumbol unexpected errors varam.
Aa errors handle cheythu program smoothly continue cheyyaan aanu Error Handling use cheyyunnath.

a = 10
b = 0

print(a / b)

print("Program completed") #=ZeroDivisionError

# Kaaranam oru number-ne zero kondu divide cheyyaan pattilla.
# Athukond program avide stop aakum. Program completed execute aavilla.

Methods used for Error Handling:-
1. try      :Error varaan chance ulla code
2. except   :Error handle cheyyunnu
3. else     :Error illenkil execute aakunnu
4. finally  :Always execute aakunnu
5. raise    :Manually exception generate cheyyunnu


#  eg:_

try:
    num1 = 10
    num2 = 0

    result = num1 / num2

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Result:", result)

finally:
    print("Program completed")

#     =Cannot divide by zero
# Program completed

raise:

raise keyword use cheyyunnath nammal manually 
oru exception generate cheyyaan aanu.

age = 15

if age < 18:
    raise ValueError("Age must be 18 or above")

# =ValueError: Age must be 18 or above




Error	         -    Meaning
ZeroDivisionError:	Number divided by zero
ValueError	     :  Invalid value
TypeError	     :  Wrong data type operation
NameError	     :  Undefined variable use cheyyumbol
IndexError	     :  Invalid list index access cheyyumbol
KeyError	     :  Dictionary-il illatha key access cheyyumbol
FileNotFoundError:	File kandethaan kazhiyathappol

//////////////////////////

TYPE OF ERRORS:

Python-il mainly 3 types of errors und:
1. Syntax Error  :Syntax Error occurs when we do not follow the rules or syntax of Python.

# eg:-
if 10 > 5
    print("Ten is greater")

    =SyntaxError: expected ':'[ why showing error? =if condition kazhinju colon (:) kodukkan marannu.]

2. Runtime Error:code syntax correct aanu. Pakshe program run cheyyumbol oru problem undaakunnu.

# eg:-
a = 10
b = 0

print(a / b)

=ZeroDivisionError: division by zero[Kaaranam oru number-ne zero kondu divide cheyyaan kazhiyilla.
                 
                                     ]
3. Logical Error:code-il syntax error illa, runtime error-um illa. Pakshe nammal kodutha logic thettaanu.

eg:-

a = 10
b = 20

result = a - b

print(result)=-10
Ivide namukku randu numbers add cheyyan aanu vendath. Pakshe mistake aayi subtraction (-) use cheythu.