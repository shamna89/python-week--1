class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def display_product(self):
        print("Product")
        print("Name:", self.name)
        print("Price:", self.price)
        print("Stock:", self.stock)

    def update_stock(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
        else:
            print("Not enough stock for", self.name)


class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = []

    def add_to_cart(self, product, quantity):
        if product.stock >= quantity:
            self.cart.append((product, quantity))
        else:
            print("Sorry, only", product.stock, "items left in stock")


class Sale:
    def __init__(self, customer):
        self.customer = customer
        self.total = 0

    def calculate_total(self):
        for product, quantity in self.customer.cart:
            self.total += product.price * quantity
        return self.total

    def checkout(self):
        print("---------- Checkout for", self.customer.name, "----------")

        for product, quantity in self.customer.cart:
            product.update_stock(quantity)
            print(f"{quantity} x {product.name} = {product.price * quantity}")

        print("Total Bill:", self.calculate_total())
        print("Purchase completed successfully\n")


p1 = Product("Laptop", 55000, 10)
p2 = Product("Headphones", 2500, 20)
p3 = Product("Mouse", 700, 15)

# p1.display_product()
# p2.display_product()
# p3.display_product()

c1 = Customer("Arjun")
c2 = Customer("Kiran")

c2.add_to_cart(p1, 2)
c1.add_to_cart(p1, 1)
c1.add_to_cart(p2, 2)
c1.add_to_cart(p3, 3)

sale = Sale(c1)
sale2 = Sale(c2)

sale.checkout()
sale2.checkout()

print("Updated product after sale")
p1.display_product()
p2.display_product()
p3.display_product()


# //////////////////////////// encapsulation
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


c = Circle(5)
r = Rectangle(4, 6)

print(f"Area of Circle: {c.area():.2f}")
print(f"Area of Rectangle: {r.area()}")

# ////////////////////////////abstraction and encapsulation combined
from abc import ABC, abstractmethod


class Course(ABC):
    @abstractmethod
    def course_duration(self):
        pass


class PythonCourse(Course):
    def course_duration(self):
        print("Duration: 3 months")


class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def get_details(self):
        return f"Name: {self.__name}, Marks: {self.__marks}"


c = PythonCourse()
c.course_duration()

s = Student("Raju", 73)
print(s.get_details())
# ////////////////////////////////

from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def make_payment(self, amount):
        pass


class CreditCardPayment(Payment):
    def make_payment(self, amount):
        print(f"Paid ${amount} using Credit Card")


class UPIPayment(Payment):
    def make_payment(self, amount):
        print(f"Paid ${amount} using UPI")


class WalletPayment(Payment):
    def make_payment(self, amount):
        print(f"Paid ${amount} using Wallet")


def process_payment(payment_method, amount):
    payment_method.make_payment(amount)


p1 = CreditCardPayment()
p2 = UPIPayment()
p3 = WalletPayment()

process_payment(p1, 500)
process_payment(p2, 300)
process_payment(p3, 1000)

# =Paid $500 using Credit Card
# Paid $300 using UPI
# Paid $1000 using Wallet
# ///////////////////////////////

def decorator(func):
    def wrapper():
        print("Attendance marked")
        func()
        print("Class finished")
    return wrapper


@decorator
def student():
    print("Student attending class")


student()
