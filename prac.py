class Account():
    def __init__(self, balance, account_no):
        self.balance = balance
        self.account_no = account_no

    def get_debit(self, amount):
        self.balance = self.balance - amount
        print(f"debit amount = {self.balance}")
     
    def get_credit(self, amount):
        self.balance = self.balance + amount
        print(f"credit amount = {self.balance}")
    
acc1 = Account(10000, "AX345")
acc1.get_debit(1000)
acc1.get_credit(1500)

# Q1
class Smartphone():
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def discount(self):
        ten_per_price = self.price*0.1
        new_price = self.price - ten_per_price
        print(f"the discount price = {new_price}")

phone = Smartphone("Apple", "iphone 15", 1000)
phone.discount()

# Q2
class Student():
    def __init__(self, name, grade):
        self.name = name
        self.__grade = grade

    def set_grade(self, new_grade):
        if(self.__grade>=0 and self.__grade<=100):
            self.__grade = new_grade
        else:
            print("invalid grade")
    
    def show_grade(self):
        print(f"{self.name}, your grade is changed to {self.__grade}")
s1 = Student("Harry", 89)
s1.set_grade(95)
s1.show_grade()

# Q3
class CoffeeMachine():
    def __boil_water(self):
        print("boil some water")
    def __filter_coffee(self):
        print("put in filter coffee")
    def __add_milk(self):
        print("add some milk")

    def make_coffee(self):
        print("steps to make coffee")
        self.__boil_water()
        self.__filter_coffee()
        self.__add_milk()

coffee = CoffeeMachine()
coffee.make_coffee()