# Q1
class circle:
    def __init__(self, r):
        self.radius = r

    def area(self):
        print((self.radius**2)*3.14)

    def perimeter(self):
        print(2*3.14*self.radius)

c1 = circle(21)
c1.area()
c1.perimeter()

# Q2
class Employee:
    def __init__(self, role, dep, salarey):
        self.role = role
        self.department = dep
        self.salarey = salarey
    
    def Show_details(self):
        print(self.role)
        print(self.department)
        print(self.salarey)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("software engineer", 'Data analyst', '1.5 lakhs')
E1 = Engineer("Seraphania", 23)
print(E1.name)
print(E1.age)
E1.Show_details()

# Q3
class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, order2):
        print(self.price > order2.price)

order1 = Order("Gold", 500000)
order2 = Order("Silver", 450000)
order3 = order1 > order2
    