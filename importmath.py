IMPORT MATH:=

>Python-il already available aya mathematical functions aanu math module-il ullath.

EG:-
>Square root calculate cheyyan.
>Power calculate cheyyan.
>Factorial find cheyyan.
>Ceiling and floor values find cheyyan.
>Pi value use cheyyan

eg:-

import math #Math module import cheyyunnu.

print(math.sqrt(49))#=7.0 Math module-il ulla sqrt() function call cheyyunnu.

>Important functions in math module

A. math.sqrt() #square root finding

import math

print(math.sqrt(64))
print(math.sqrt(25))
print(math.sqrt(49))

B. math.pow() =Oru number-inte power calculate cheyyan use cheyyunnu.

import math

print(math.pow(2, 3))#=→ 2 × 2 × 2 = 8
print(math.pow(5, 2))
#=8.0
# 25.0

C. math.factorial() =Oru number-inte factorial find cheyyan use cheyyunnu.
# factorial means oru number-il ninn 1 vare ulla positive integers
# 5!=5*4*3*2*1 ,5!=120

eg:-
import math

print(math.factorial(5))#=120 (5! = 5 × 4 × 3 × 2 × 1 = 120.)

D. math.ceil() =Oru number-ne next highest integer value-lekku round up cheyyunnu.
decimal value undenkil athine adutha valiya integer aakki maattum.
 eg:-

import math

print(math.ceil(4.2))
print(math.ceil(5.7))
print(math.ceil(8.1))#=5,6,7

explanation:Decimal value ethra cheruthaanenkilum next whole number aanu kittuka.
4.2 → 5
5.7 → 6
8.1 → 9

E. math.floor()=Oru number-ne nearest lower integer value-lekku round down cheyyunnu.
# decimal number undenkil athine athinekkal cheruthaaya nearest whole number aakki maattum.
eg:-

import math

print(math.floor(4.8))
print(math.floor(5.9))
print(math.floor(8.2))#=4,5,8
# 4.8 → 4
# 5.9 → 5
# 8.2 → 8

F.math.pi #=Pi ennath mathematics-il use cheyyunna oru mathematical constant aanu. Its approximate value:
# pi = 3.141592653589793
eg:-
import math

print(math.pi)
#=3.141592653589793

# math → Math module-ne access cheyyunnu.
# pi → Pi-yude value access cheyyunnu.
math.pi-yude output eppozhum same aanu.

G. math.fabs() =Oru number-inte absolute value float format-il return cheyyunnu.
Oru number negative aanenkil athinte positive value return cheyyum. Positive number aanenkil same value thanne return cheyyum.

eg:-
import math

print(math.fabs(-10))
print(math.fabs(20))
print(math.fabs(-5.5))
#=10.0
# 20.0
# 5.5