import random
import time
player1 = dict()
player1["name"]=input("Enter player 1 name: ")
player1["total score"]=0

player2 = dict()
player2["name"]=input("Enter player 2 name: ")
player2["total score"]=0

player3 = dict()
player3["name"]=input("Enter player 3 name: ")
player3["total score"]=0

player4 = dict()
player4["name"]=input("Enter player 4 name: ")
player4["total score"]=0

player5 = dict()
player5["name"]=input("Enter player 5 name: ")
player5["total score"]=0

players = [player1, player2, player3, player4, player5]

chances = 5

while chances > 0:
    for player in players:
        print(f"\n{player['name']}'s turn to roll the dice")
        print("Rolling the dice...")
        time.sleep(2)
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        print("dice1:", dice1)
        print("dice2:", dice2)
        total_score = dice1 + dice2
        print("Total score this round:", total_score)
        player["total score"] += total_score
    chances -= 1
print("\nFinal Scores:")
for player in players:
    print(f"{player['name']}: {player['total score']} points")