


players = []
import random
dice_faces = [1,2,3,4,5,6]
chances = 5
while chances > 0:
    dice_amount = int(input("Enter the dice amount to roll (or 0 to exit): "))
    if dice_amount == 0:
        break
    name = input("Enter player name: ")
    while dice_amount != 0:
        roll = sum(random.choice(dice_faces) for _ in range(dice_amount))
        players.append((name, roll))
        dice_amount = int(input("Enter the dice amount to roll (or 0 to exit): "))
        if dice_amount != 0:
            name = input("Enter player name: ")
    chances -= 1
print("total players:", len(players))        
print("Players and their dice rolls:")
for player, roll in players:
    print(f"{player}: {roll} rolls left: {chances}")
if players:
    winner = max(players, key=lambda x: x[1])
    print(f"Winner: {winner[0]} with a roll of {winner[1]}")
    print(f"players overall dice rolls: {sum(roll for _, roll in players)}")
else:
    print("No players entered.")
