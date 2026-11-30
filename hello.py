#print("Hello World")

#i =int(input("Enter first number:-"))

#if(i>=18):
#    print("allowed to vote")
#else:
#    print("not allowed")    

#Balance 
#min_bal =2000
#bal =8000
#with_amt=int(input("Enter the amount:-"))

#a=with_amt
#if(a>min_bal):
#    print("Maintain sufficient balance")
#elif(a>bal):
#    print("Insufficient Balance")    
#else:
#    print("Collect your Money") 

#math operation
#a=int(input("Enter the first number:-"))
#b=int(input("Enter the second number:-"))
#c=int(input("Enter the operation to perform \n 1:Addition \n 2:Subtraction \n 3:Multiplication \n 4:Division \n :"))

#if (c == 1):
 #   print("Addition:-",a+b)

#elif(c == 2):
#    print("Subtraction:-",a-b)

#elif(c == 3):
#    print("Multiplication:-",a*b)

#elif(c == 4):
#    print("Division:-",a/b)

#else:
#    print("Invalid operation!")  

#bank
bal = 10000
isRunning = True

while isRunning:

    c = int(input("\nEnter the operation to perform:\n1: Check Balance\n2: Withdraw Amount\n3: Deposit Amount\n4: Exit\n: "))

    match(c):

        case 1:
            print("Current Balance:", bal)

        case 2:
            with_amt = int(input("Enter the amount to withdraw: "))

            if with_amt > bal:
                print("Insufficient Balance")
            else:
                bal -= with_amt
                print("Transaction Successful")
                print("Remaining Balance:", bal)

        case 3:
            dep = int(input("Enter the amount to deposit: "))
            bal += dep
            print("New Balance:", bal)

        case 4:
            isRunning = False
            print("Thank you for using our Banking System!")

        case _:
            print("Incorrect Input")
    