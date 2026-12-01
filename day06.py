'''class Person:
    dept = "AIML"
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def getAge(self):
     return self.age

p1 =Person("Pranay", 20)
p_name = p1.name
print(f"Name = {p_name}")

p_age = p1.getAge()#get age by using function
print(f"Age = {p_age}")

p_dept = p1.dept
print("Dept ==",p_dept)'''

'''import math
class Area:
    def _init_(self,radius):
        self.radius = radius
    def getRadius(self):
        self.radius = int(input("Enter radius:-"))
        return self.radius
    def getArea(self):
        area = self.radius * 3.14 **2
        return area
    def getPerimeter(self):
        peri = self.radius * math.pi *2
        return peri
c1 = Area()
a_circle = c1.getRadius()
print(a_circle)
a_area = round(c1.getArea(),2)
print(a_area)
a_peri = round(c1.getPerimeter(),2)
print(a_peri)'''

#create a class as course_info-collegename
#print - My course is {Course_name} of duration {number} at {collegename}

'''class course_info():
    def __init__(self,college_name):
        self.college_name = college_name
    def getcourse(self):
        course = text(input("Enter the course name"))
        return course
    def getDuration(self):
        duration = input("Enter duration of the course")
        return duration 
ci = course_info("Saraswati college of Engineering")    
cii = course_info("VJTI")    
c_course = ci.getcourse
print(f"Course name = {c_course}")    
c_duration = ci.getDuration()
print(f"Duration of the course is {c_duration}")
print(f"My course is {c_course} of duration {c_duration}")'''



