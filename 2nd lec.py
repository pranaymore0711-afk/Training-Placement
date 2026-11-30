balance = 10000
choice = 0

def deposit():
    global balance
    depo = int(input("Enter the amount to be deposited: "))

    if depo <= 0:
        print("Invalid amount")
    else:
        balance += depo
        print(f"Rs.{depo} is deposited successfully")

def withdraw():
    global balance
    withdraw_amt = int(input("Enter the amount to withdraw: "))

    if withdraw_amt <= 0:
        print("Invalid amount")
    elif withdraw_amt > balance:
        print("Insufficient balance")
    else:
        balance -= withdraw_amt
        print(f"Rs.{withdraw_amt} is withdrawn successfully")

def show_balance():
    print(f"Your current balance is Rs.{balance}")

while choice != 4:

    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")

    try:
        choice = int(input("Select an option: "))

        if choice == 1:
            deposit()

        elif choice == 2:
            withdraw()

        elif choice == 3:
            show_balance()

        elif choice == 4:
            print("Thank you! Goodbye.")

        else:
            print("Invalid option, try again")

    except ValueError:
        print("Please enter numeric value")

    try:
      num = int(input("Enter any number"))
      result = 100/num

      print("result=",result)
    except ValueError:
        print("please enter numeric value")  
    except ZeroDivisionError:
        print(0)    
    except NameError:
        print("Variable is not declared.")   
    finally: 
        print("In finally block")     