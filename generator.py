GENARATOR:-

Generator-inde main purpose: Values one by one produce cheyyuka, memory efficient aayi work cheyyuka.



 YIELD:-Generator-il use cheyyunna important keyword aanu yield.
Oru value return cheyyum.
Function execution temporary aayi pause cheyyum.
Next value request cheyyumbol execution continue cheyyum.

eg:-
def numbers():
    yield 10
    yield 20
    yield 30

x = numbers()

print(next(x))
print(next(x))
print(next(x))
=10
20
30

numbers() call cheyyumbol function-inde execution immediately start aavilla.
Ivide next() call cheyyumbol generator execution start aakum.
- First yield 10 execute aakum.
- 10 return cheyyum.
- Execution pause aakum.
aginn next one execute cheyyum

Oru generator-il ella values-um kazhinjaal veendum next() call cheythaal StopIteration exception varum.

>Generator values access cheyyaan next() maathramalla, for loop-um use cheyyaam.

eg:-
def numbers():
    yield 10
    yield 20
    yield 30

for i in numbers():
    print(i)
    # =10
    #  20
    #  30
    
ivide for loop automatically oro value-um edukkunnu. Generator finish aakumbol loop stop aakum.

# return	                            yield
# Function execution stop cheyyunnu 	Function execution pause cheyyunnu
# Usually oru result return             cheyyunnu	Values one by one produce cheyyunnu
# Function state preserve cheyyilla	    Execution state preserve cheyyum
# Normal functions-il use cheyyunnu	    Generator functions-il use cheyyunnu

using return:-

def test():
    return 10

print(test()) #=10

 using yield:-

def test():
    yield 10
    yield 20

x = test()

print(next(x))
print(next(x)) #=10
                #20

# Generator → Special type of function.
# yield → Value return cheythu execution pause cheyyunnu.
# next() → Next value edukkunnu.
# Generator → Memory efficient aanu.