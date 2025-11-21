import random
balance = 1000
while balance > 500: 
    print("you can still get money")
    random_number = (500, 1000)  
    if random_number == 999:
        balance += 100  
    else:   
        balance -= 200
    