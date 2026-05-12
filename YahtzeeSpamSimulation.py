# -*- coding: utf-8 -*-
"""
Created on Tue Apr 22 04:12:41 2025

@author: myq14
"""

import random
from Scores import U,L,Updatescores
from GetScore import getscore
from Rerolls import yahtzee_reroll


Upper = U()
Lower = L()

scoresheet = Updatescores(Upper, Lower)


def YahtzeeSpamSim():
    Upper = U()
    Lower = L()

    scoresheet = Updatescores(Upper, Lower)
    for j in range(1,14):
        dice = []   
        
        for die in range(5):
            dice.append(random.randint(1, 6))
            
        
        reroll = 2
        while reroll > 0:
            reroll_dice = yahtzee_reroll(dice)
            reroll = reroll - 1
        
            for i in reroll_dice:
                dice[int(i)] = random.randint(1, 6)
 
        available_cat = [key for key in Upper if Upper[key] is None and key != 'Bonus'] + \
            [key for key in Lower if Lower[key] is None and key != 'Yahtzee Bonus']
        high_score = 0
        high_cat = None
        for c in available_cat:
            s = getscore(c,dice)
            if s>high_score:
                high_score=s
                high_cat=c
        cat = high_cat
        if high_cat==None:
            if len(available_cat)>1:
                if '12' in available_cat:
                    available_cat.remove('12')
            cat = random.choice(available_cat)
        else:
            cat = high_cat
        score = 0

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
        
        if cat in Upper.keys():
            Upper[cat]=score
        elif cat in Lower.keys():
            Lower[cat]=score
            
        scoresheet = Updatescores(Upper, Lower)
            
        
    if sum(Upper.values())>=63:
        Upper['Bonus']=35
    scoresheet = Updatescores(Upper, Lower)
    
    return scoresheet
# print(YahtzeeSpamSim().values())
# print(sum(YahtzeeSpamSim().values()))