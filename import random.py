import random

balance = 1000

while balance > 0:
    print(f"Your current balance is ${balance}")
    bet = int(input("Enter your bet amount (0 to quit): "))
    
    if bet == 0:
        print("Thanks for playing!")
        break
    
    if bet > balance:
        print("You don't have enough money!")
        continue
        
    guess = int(input("Guess a number between 500 and 1000: "))
    computer_number = random.randint(500, 1000)
    
    print(f"The number was: {computer_number}")
    
    if guess == computer_number:
        winnings = bet * 2
        balance += winnings
        print(f"You won ${winnings}!")
    else:
        balance -= bet
        print("Sorry, you lost!")
    
    if balance <= 0:
        print("Game over! You're out of money!")