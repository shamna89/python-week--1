ABSTRACTION=Oru object engane work cheyyunnu ennulla internal details hide cheythittu,
namukku aavashyamulla features maathram show cheyyunnathaanu

> Python-il Abstraction implement cheyyaan ABC and abstractmethod use cheyyaam.
    #  ABC – Abstract Base Class create cheyyaan use cheyyunnu.
    #  @abstractmethod – Abstract method define cheyyunnu.

from abc import ABC, abstractmethod

class Car(ABC):

    @abstractmethod
    def start(self):
        pass


class BMW(Car):

    def start(self):
        print("BMW starts with a button")


class Audi(Car):

    def start(self):
        print("Audi starts with a key")


c1 = BMW()
c2 = Audi()

c1.start()
c2.start()

# BMW starts with a button
# Audi starts with a key