#ACCESS MODIFIER
#   
# class-il ulla data aarkku access cheyyaam ennu control cheyyaan use cheyyunnathaanu Access Modifiers

#1.Public
#2.Protected
#3.Private

#1. Public Access Modifier
#
#variable-um method-um evide ninnum access cheyyaan vendi available aanu.

class Student:
    def __init__(self):
        self.name = "Shamnu"

s = Student()

print(s.name)
#=shmnu

#- s.name use cheythu class-inu purath ninnu access cheyyaam.
#Public variable-ne class-inakathum purathum access cheyyaan pattum.


#2. protected Access Modifier
#
#variable-um method-um class-inakathum athinte child classes-ilum use cheyyaan vendi indicate cheyyunnathaanu.
#Python-il protected variable-nu munpil single underscore (_) use cheyyum.
#
class Parent:
    def __init__(self):
        self._age = 20

class Child(Parent):
    def show(self):
        print(self._age)

c = Child()
c.show()
#=20
#
#- self._age — protected aayi indicate cheyyunna variable.
#- Child, Parent-inte child class aanu.
#- Athukondu Child-il ninnu _age access cheyunnu.
#Important: Python-il _age direct aayi access cheyyunnath technically possible aanu. 
#Single underscore ennath mainly oru convention aanu — “ith internal use-inullathaanu” enna signal.
#
#
#3. Private Access Modifier
#
#Private ennu paranjaal, class-inakath maathram use cheyyaan vendi indicate cheyyunna variable-um method-um aanu.
#Python-il private variable-nu munpil double underscore (__) use cheyyum.
#
class Bank:
    def __init__(self):
        self.__balance = 1000

    def show_balance(self):
        print(self.__balance)

b = Bank()
b.show_balance()
#=1000
#self.__balance — private aayi indicate cheyyunna variable.
#show_balance() method class-inakathulla balance access cheyyunnu.
#show_balance() vazhi balance display cheyyunnu.


#Public	      name	  Evide ninnum access cheyyaam
#Protected	 _name	  Internal use-inulla signal; child classes-il use cheyyaam
#Private	__name	  Direct access class-inu purath restrict cheyyaan name-mangling use cheyyum

# name    → Public
# _name   → Protected
# __name  → Private