# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 02:33:12 2026

@author: Mona Ghorbi
"""

#-------------Session8-----Taklif6-------شبیه ساز مسابقات تاس و جوایز-------

import random

players = ["Ali", "Sara", "Reza", "Amir", "Neda"]

print("===== Dice Tournament =====")

random.shuffle(players)


players_scores = []

for player in players:
    player_score = {}
    first = random.randint(1, 6)
    second = random.randint(1, 6)
    third = random.randint(1, 6)
    score = first + second + third
    player_score["player"] = player
    player_score["score"] = score
    players_scores.append(player_score)
    print(f"{player}: [{first}, {second}, {third}]-> Score: {score}")


highest_score = players_scores[0]["score"]

for player in players_scores:
    highest_score = max(highest_score,player["score"])
    
highest_scores = []
for player in players_scores:
    if player["score"] == highest_score:
        highest_scores.append(player)
        
if len(highest_scores) == 1:
    winner = highest_scores[0]
else:
    winner = random.choice(highest_scores)
   
winner_prize = random.uniform(100, 500)
lucky_player = random.choice(players)
medals = ["Gold", "Silver", "Bronze"]
lucky_prize = random.choices(medals,weights=[5,25,70])

print(f"winner: {winner["player"]}")
print(f"winner's prize: ${winner_prize:.2f}")
print(f"Lucky player: {lucky_player}")
print(f"Lucky prize: {lucky_prize[0]}")

