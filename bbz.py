import random

balance = 20

while balance > 0:
print(f"Your current balance is ${balance}")

spins = int(input("How many spins do you want? "))

if spins == 0:
        print("Thanks for playing!")
        break
    
    if spins > balance:
        print("You don't have enough spins")
        continue
        
    obtain = int(input("Get a style between flash,flash,ace,ace,ace,chrollo,chrollo,asta,yami, yami,yuno: "))
    computer_style = random.randint(flash,flash,ace,ace,ace,chrollo,chrollo,asta,yami, yami,yuno )
    
    print(f"The number was: {computer_style}")
    
    if guess == computer_style:
        winnings =  * 2
        balance += winnings
        print(f"You won ${winnings}!")
    else:
        balance -= bet
        print("Sorry, you lost!")
    
    if balance <= 0:
        print("Game over! You're out of money!")