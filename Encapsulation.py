ENCAPSULATION=Oru class-inullil data-yum athine work cheyyikkunna methods-um orumichu store 
cheyyukayum, data access cheyyunnath control cheyyukayum cheyyunnathaanu Encapsulation.

class Bank:
    def __init__(self):
        self.__balance = 1000

    def deposit(self, amount):
        self.__balance += amount

    def show_balance(self):
        print("Balance:", self.__balance)


b = Bank()

b.deposit(500)
b.show_balance()

#=Balance: 1500

# class Bank: – Bank enna class create cheyyunnu.
# self.__balance = 1000 – Balance data store cheyyunnu.
# deposit() – Balance increase cheyyaan use cheyyunna method.
# show_balance() – Balance display cheyyaan use cheyyunna method.
# b = Bank() – Bank object create cheyyunnu.
# b.deposit(500) – 500 balance-il add cheyyunnu.
# b.show_balance() – Updated balance display cheyyunnu.

# __balance ennu double underscore use cheythath Python-il name mangling enable 
# cheyyum. Ithu direct access difficult aakkum; complete security lock alla.