#Multiplaction table
'''
num = int(input("Enter a number:-"))
print(f"Multiplaction Table of {num}")
for i in range (1,15):
    print(f"{num*i}")
    '''

#swapping of two numbers
'''
a = 10
b = 20
a,b = b,a
print(f" a = {a}")
print(f" b = {b}")    
'''

#Finding greatest number
'''
a = int(input("Enter a number:-"))
b = int(input("Enter a number:-"))
c = int(input("Enter a number:-"))

if (a>b and a>c):
    print("a is greater")
elif (b>a and b>c):
    print("b is greater")
else:
    print("c is greater") 
    '''

#fahrenheit to celsius 
'''
far = float(input("Enter the temperature:-")) 
print(f"Temperature in celsius:-{(5/9)*(far-32)}")          
'''

#check the number of vovels from text 
'''text = "Hello Pranay"
vowel = "aeiou"
count = 0
list = []
for char in text:
    if char in vowel and char not in list:
        list.append(char)
        count +=1
print(f"Number of vowles = {count}")  
print(f"vowels = {list}")   '''

''' num_list = [34,45,90,55,80,12,34]
list_5 = []
for num in num_list:
    div = num % 5
    if div == 0 or div == 5:
        list_5.append(num)
print(list_5)


#print unique elements from the list
unique = list(set(list_5))
print(unique)
'''
#leap year
'''year = int(input("Enter the year:-"))
if year % 4 == 0:
        print(f"{year} is a leaf year")
else:
        print(f"{year} is not a leaf year:")    
        '''

#print
'''for i in range(1,6):
    for j in range (i):
         print(j,end=" ")
    print("\n")
'''

#Reverse the digits of the number
'''
num = int(input("Enter any number with more than 2 digits: "))
rev_num = 0

while num > 0:
    digit = num % 10
    rev_num = rev_num * 10 + digit
    num = num // 10

print("Reversed number =", rev_num)
'''

#palindrome number
'''num = int(input("Enter any number with more than 2 digits: "))
temp = num
print(num)
rev_num = 0
while num > 0:
    digit = num % 10
    rev_num = rev_num * 10 + digit
    num = num // 10
print(f"reversed number is {rev_num}")
if temp == rev_num:
    print(f"{temp} is a palindrome")   '''

#Addition of n number 
'''num =int(input("Enter the number:-"))
count =num
sum = 0 
while count > 0:
    sum +=count
    count -= 1
print(sum) '''

#find the largest from the list
'''list = [11,14,3]
largest = 0
for num in list:
    if num > largest:
        largest = num 
print(largest)  
'''

#smallest from the list 
'''list = [11,14,3]
print(list)
smallest = list[0]
for num in list:
    if num < smallest:
        smallest = num 
print (f"smallest number is {smallest}")   '''

#print the count of odd and even number in a list 
'''list = [1,2,3,4,5,6,7,8,9]
even_num = 0
odd_num = 0
for num in list:
    if num%2 == 0:
        even_num+=1
    else:
        odd_num+=1
print(even_num,odd_num)      '''

#simple function add subtraction multiplaction division 
'''num1 = int(input("Enter first number:-"))
num2 = int(input("Enter second number"))
def add(num1,num2):
    print(num1 + num2)
def sub(num1,num2):
    print(num1 - num2)    
def mul(num1,num2):
    print(num1 * num2)
def div(num1,num2):
    print(num1 / num2)

add(num1,num2)
sub(num1,num2)
mul(num1,num2)
div(num1,num2)  '''

#temperature coversion using function 
'''frah = int(input("Enter the temperature in farenheit:-"))
def convert(frah):
    print(f"Temperature in celsius={(5/9*(frah-32))}")

convert(frah)    '''

#Area of a circle
'''radius = int(input("Enter the radius of the circle "))
def area(radius):
    A = 3.14*radius*radius
    print(f"Area of the circle with {radius} is {A}")
area(radius)    '''

#calculate simple interest 
'''principle = int(input("Enter the principle amount"))
Time = float(input("Enter time in a years"))
def interest(principle,time,rate=0.7):
    print(f"simple interest on amount {principle} is {(principle *time*rate)/100}")
interest(principle,Time)  '''

#create dictionary of countries and capitals and print
'''world = {
    "India" : "Delhi",
    "Japan" : "Tokyo",
    "France" : "Paris",
    "Australia" : "Cambara",
    "Nepal" : "Katmandu",
}
print("----Countries----")
for keys in world.keys():
    print(keys)

print("----Capitals----")
for values in world.values():
    print(values)    

def GetCapitals(world,country):
    capital = world.get(country)
    print(capital)
GetCapitals(world,"India")    '''

#Create a student dictionary and print marks of the student from dictionary
student = {
    "name": "Pranay",
    "marks": 100
}

def marks(name, student):
    result = student.get("marks")
    print(f"{name} scored {result} marks")

marks("Pranay", student)   

          