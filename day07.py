#Define a class calculator and define 4 methods add sub mul div
#create object of the class pass 2 numbers and call the function

'''class calculator:
    def __init__(self):
        pass

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        return a / b


c1 = calculator()

print(c1.add(1, 2))
print(c1.sub(5, 2))
print(c1.mul(2, 3))
print(c1.div(10, 2))'''

'''import math 

class shape: # parent class
    def calc_area():
        pass
    def calc_peri():
        pass

class circle(shape): #child class

    def __init__(self,r):
        self.r = r

    def calc_area(self,r):
        return math.pi * r * r 

    def calc_peri(self,r):
        return 2 * math.pi * r 

r = int(input("Enter the radius:-"))
c1 = Circle(r)

print("Area of Circle:", c1.calc_area())
print("Perimeter of Circle:", c1.calc_peri())'''

'''import math

class Shape:  # Parent class
    def calc_area(self):
        pass

    def calc_peri(self):
        pass


class Circle(Shape):  # Child class

    def __init__(self, r):
        self.r = r

    def calc_area(self):
        return math.pi * self.r * self.r

    def calc_peri(self):
        return 2 * math.pi * self.r


r = int(input("Enter the radius: "))

c1 = Circle(r)

print("Area of Circle:", c1.calc_area())
print("Perimeter of Circle:", c1.calc_peri())'''

'''class animal:
    def getName(self):
        pass
    def getNooflegs(self):
        pass

class Dog(animal):
    def __init__ (self,name,no_of_legs):
        self.name = name 
        self.no_of_legs = no_of_legs
    def getName(self,name):
        return name
    def getNooflegs(self,legs):
        return legs

name = input("Enter name of the dog:-")
legs = 4

dog = Dog(name,legs)
dog.getName(name)
dog.getNooflegs(legs)
print(f"Name of the dog is {dog.getName(name)}")
print(f"No of legs dog has {dog.getNooflegs(legs)}")'''

#use of super keyword
'''class company:
    def get_company_name(self):
        print("In parent class company:-")
        return 'Google'

class Employee(company):
    def info(self):
        #calling the superclass method using super()function
        c_name = super().get_company_name()
        print("Pranay works at",c_name)

# crating object of child class
emp = Employee()
emp.info()
#emp.get_comapany_name()'''

class vehicle():
    def vehical_info(self):
        print("In vehical class")

class car(vehicle):
    def car_info(self):
        print("In the class")

class SportCar(car):
    def  sport_info(self):
        print("In SportCar class")

sc = SportCar()
sc.sport_info()
sc.car_info()
sc.vehical_info()                


