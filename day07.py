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

'''class vehicle():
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
sc.vehical_info() '''

#class mothe class father inheritance from mothe and child inherit from father

'''class Mother():
    def Mother(self):
        print("In the Mother class")

class Father(Mother):
    def Father(self):
        print("In the Father class")

class Son(Father):
    def Son(self):
        print("In the Child class")

c = Son()
c.Son()
c.Father()
c.Mother()'''

#Multiple Inheritance
'''class person():
    def person_info(self,name,age):
        print("In person class")
        print('Name:',name,'Age:',age)

class company:
    def company_info(self,company_name,location):
        print('Inside Company class')
        print('Name:',company_name,'location:',location)

class Employee(person,company):
    def Employee_info(self,salary,skill):
        print('Inside Employee class')
        print('Salary:',salary,'skill:',skill)    

#Create object of Employee
emp = Employee()
emp.Employee_info(120000,'Machine Learning')
emp.company_info('Google','Pune')
emp.person_info('Pranay',20) '''


#Hybrid Inheritance
'''class Vehicle():
    def vehical_info(self):
        print("In vehical class")
class Car(Vehicle):
    def car_info(self):
        print("In car class")
class Truck(Car):
    def truck_info(self):
        print("In truck class")
class SportCar(Truck,Vehicle):
    def sport_info(self):
        print("In sportcar class")


sc = SportCar()
sc.sport_info()
sc.car_info()
sc.vehical_info()
sc.truck_info()'''

'''class student():
    def __init__(self,name,roll_no,marks):
        self.marks = marks

    def display(self):
        print(f"Name={self.name}")
        print(f"Roll No = {self.roll_no}")
        print(f"Marks = {self.marks}")

class StudentManagementSystem():
    def __init__ (self):
        self.studentlist = []

    def add_student(self,name,roll_no,marks):
        self.studentlist.append(student)
        return True

    def display_students(self):
        for students in self.studentlist:
            student.display

def main():
    system = StudentManagementSystem()
    system.add_student("Pranay",11,100)
    system.display_students()

if __name__ == "__main__":
    main() '''

class Student():
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(f"Name = {self.name}")
        print(f"Roll No = {self.roll_no}")
        print(f"Marks = {self.marks}")
        
class StudentManagementSystem():
    def __init__(self):
        self.studentlist = []

    def add_student(self,name,roll_no,marks):
        students = Student(name,roll_no,marks)
        self.studentlist.append(students)
        return True

    def display_students(self):
        for students in self.studentlist:
            students.display()

    def find_student(self,roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                student.display()
                return student

def main():
    system = StudentManagementSystem()
    system.add_student("Pranay",11,100)
    # system.display_students()
    system.find_student(11)

if __name__ == "__main__":
    main()
