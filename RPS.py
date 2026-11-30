#rock paper scissor

import random 

print("---- ROCK PAPER SCISSORS ----")
print("1. Rock\n2. Paper\n3. Scissors\n4. Quit")

while True:
    ch = int(input("\nEnter your choice: "))

    if ch == 4:
        print("Game Over!")
        break

    if ch not in [1, 2, 3]:
        print("Invalid Choice!")
        continue

    comp_ch = random.randint(1, 3)

    print("Computer choice:", comp_ch)

    if ch == comp_ch:
        print("Draw!")

    elif (ch == 1 and comp_ch == 3) or \
         (ch == 2 and comp_ch == 1) or \
         (ch == 3 and comp_ch == 2):
        print("You Win!")

    else:
        print("Computer Wins!")
        

