import random

# Define list of obtainable styles
styles = ["flash", "flash", "ace", "ace", "ace", "chrollo", "chrollo", "asta", "yami", "yami", "yuno"]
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
    
    # Get user's choice
    obtain = input("Choose a style (flash/flash/flash/ace/ace/ace/ace/chrollo/chrollo/asta/yami/yami/yuno): ").lower()
    
    # Randomly select a style from the list
    computer_style = random.choice(styles)
    
    print(f"You got: {computer_style}")
    
    if obtain == computer_style:
        winnings = spins 
       
        print(f"You won ${spins}!")
    else:
        balance -= spins
        
    if balance <= 0:
        print("Game over! You're out of spins buy!")
    