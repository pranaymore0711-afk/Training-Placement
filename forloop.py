#For loop example
'''
for x in range(5):
    #print("Hello world")
    print(x)

for x in range(10,20):
    print(x)      
    '''
'''sum = 0
for x in range(10,21):
    sum = sum + x
    print("sum =",sum)'''

'''for x in range(0,21,2):
    even = (x + 2)
print("Even number is:-",even)    '''

#list
'''student_list = ["Pranay","Nikhil","Atharva","Ganesh"]
print(student_list)
#student_list[2] = "Mrunal"
#print(student_list[2])

for student in student_list:
    print(student)'''

'''emp_list = ["Mrunal","Kartik","Atharva","Saudnya"]
print(emp_list)
emp_list.append("Nikhil")
emp_list.remove("Mrunal")
del emp_list[0]

for emp in emp_list:
    print(emp)'''
'''
student_dict = {
    "roll_no" : 12,
    "name" : "Ganesh",
    "std" : 9,
    "marks" : 90
}
print(student_dict)

roll = student_dict["roll_no"]
print("Roll no =",roll)

student_dict ["school"] = "RF naik"
print(student_dict)

#getting all key
allkeys = student_dict.keys()
print(allkeys)

#getting all values
allvalues = student_dict.values()
print(allvalues)

for student_key in student_dict.keys():
    print(student_key)
    '''

'''emp_dict={
    "emp_id" : 11,
    "emp_name" : "Pranay",
    "emp_dept" : "AIML",
    "emp_salary" : 15000,
    "emp_exp" : "1 year"
    
}

emp_dict ["emp joinDT"] = 2025
print(emp_dict)

allkeys = emp_dict.keys()
for emp_key in emp_dict.keys():
    print(emp_key)

allvalues = emp_dict.values()
for emp_values in emp_dict.values():
    print(emp_values)    

try:
 print("Employee Department:", emp_dict)

except NameError:
 print("Error: Variable name is not defined")

print("Employee Name:", emp_dict["emp_name"])    
'''


def add(num1 , num2):
    print("Addition", num1 + num2)

num1=int(input("Enter a Number:-\n"))
num2=int(input("Enter another number:-"))
add(num1 , num2)

