# -*- coding: utf-8 -*-
"""
Created on Sat Apr 19 14:56:37 2025

@author: myq14
"""

import random
from Dice_Art import dice_art
from Scores import U,L,Updatescores


dice_art = dice_art()
Upper = U()
Lower = L()

scoresheet = Updatescores(Upper, Lower)

print("Hello. Welcome to single player Yahtzee!")
while True:
    
    game = input("Please enter if you want to play the game or if you will run a simulation (player/simulation) > ")
    valid_game = ['player','simulation']
    
    if game in valid_game:
        break
    else:
        print("\nInvalid input. Please enter either 'player' or 'simulation'\n")

if game=='player':
    for j in range(1,14):
        turn = j
        print(f"\nThis is turn #{turn}\n")
        print("Your current roll is:\n")
        dice = []
        total = 0
        
        for die in range(5):
            dice.append(random.randint(1, 6))
            
        for i in range(5):
            print(f"   Die {i+1}   ", end="")
        print()
        
        for i in range(5):
            for die in dice:
                print(dice_art.get(die)[i], end="")
            print()
        
        for die in dice:
            total += die
        print(f"total: {total}")
        
        reroll = 2
        while reroll > 0:
            while True:
                r = input(f"You can reroll {reroll} time(s). Do you want to reroll? (yes/no) > ")
                if r in ['yes','no']:
                    break
                else:
                    print("\nInvalid input. Please enter either 'yes' or 'no'\n")
            if r=='no':
                break
            else:
                while True:
                    reroll_dice = input("Please enter the numbers of die you want to reroll separated by spaces > ") 
                    reroll_dice=(reroll_dice.split())
                    if all(i in ['1', '2', '3', '4', '5'] for i in reroll_dice):
                        break
                    else:
                        print('\nInvalid input please enter the die numbers between 1-5\n')
                # print(reroll_dice)
                reroll = reroll - 1
                print("\nYour current roll is:\n")
                total = 0
        
                for i in reroll_dice:
                    dice[int(i)-1] = random.randint(1, 6)
                    
                for i in range(5):
                    print(f"   Die {i+1}   ", end="")
                print()
        
                for i in range(5):
                    for die in dice:
                        print(dice_art.get(die)[i], end="")
                    print()
        
                for die in dice:
                    total += die
                print(f"total: {total}")
        
        
        print('\nThis is your current scorecard\n')
        for key, value in scoresheet.items():
            if key != 'Bonus':
                if value != None:
                    print(f"{key}: {value}")
                else:
                    print(f"{key}: ")
        
        while True:
            cat = input("Please enter the number of the category (1-13) you want to add your score to > ")
            if cat not in (Upper.keys() | Lower.keys()):
                print('\nInvalid input please try again\n')
            elif cat in Upper.keys():
                if Upper[cat] != None:
                    print("\nThis category already has a score please choose another.\n")
                else:
                    break
            elif cat in Lower.keys():
                if Lower[cat] != None:
                    print("\nThis category already has a score please choose another.\n")
                else:
                    break
        
        score = 0
        while True:
            if cat=='1': #Ones
                score = sum(i for i in dice if i == 1)
            if cat=='2': #Twos
                score = sum(i for i in dice if i == 2)
            if cat=='3': #Threes
                score = sum(i for i in dice if i == 3)
            if cat=='4': #Fours
                score = sum(i for i in dice if i == 4)
            if cat=='5': #Fives
                score = sum(i for i in dice if i == 5)
            if cat=='6': #Sixes
                score = sum(i for i in dice if i == 6)
            if cat=='7': #3 of a kind
                if any(dice.count(x) >= 3 for x in set(dice)):
                    score = sum(dice)
            if cat=='8': #4 ofa kind
                if any(dice.count(x) >= 4 for x in set(dice)):
                    score = sum(dice)
            if cat=='9': #Full house
                if sorted([dice.count(x) for x in set(dice)]) == [2, 3]:
                    score = 25
            if cat=='10': #Small straight
                valid_straight = [{1,2,3,4}, {2,3,4,5}, {3,4,5,6}]
                if any(x <= set(dice) for x in valid_straight):
                    score = 30
            if cat=='11': #Large straight
                if sorted(set(dice)) in [[1,2,3,4,5], [2,3,4,5,6]]:
                    score = 40
            if cat=='12': #Yahtzee
                if len(set(dice))==1:
                        score = 50
            if cat=='13': #Chance
                score = sum(dice)
            if Lower['12']==50 and len(set(dice))==1:
                Lower['Yahtzee Bonus'] += 100
            if score==0:
                print("\nThe score for the selected category will be 0.\n")
                while True:
                    t = input("Are you sure you want to proceed? (yes/no) > ")
                    if t in ['yes','no']:
                        break
                    else:
                        print("\nInvalid input. Please enter either 'yes' or 'no'\n")
                if t=='yes':
                    break
                else:
                    cat = input("Please enter the number of the category (1-13) you want to add your score to > ")
            else:
                break
        
        if cat in Upper.keys():
            Upper[cat]=score
        elif cat in Lower.keys():
            Lower[cat]=score
            
        scoresheet = Updatescores(Upper, Lower)
            
        print('\nThis is your current scorecard\n')
        for key, value in scoresheet.items():
            if key != 'Bonus':
                if value != None:
                    print(f"{key}: {value}")
                else:
                    print(f"{key}: ")
        
    if sum(Upper.values())>=63:
        Upper['Bonus']=35
    scoresheet = Updatescores(Upper, Lower)
    
    print('\nYour final scorecard is:\n')
    for key, value in scoresheet.items():
        print(f"{key}: {value}")
    
    print()
    print(f"Total                           : {sum(scoresheet.values())}")
    print('\nThank you for playing Yahtzee!\n')
elif game=='simulation':
    print('\nThis is for single player yahtzee. If you want to simulate the game, please open the other file named Simulations\n')