# -*- coding: utf-8 -*-
"""
Created on Tue Apr 22 01:50:55 2025

@author: myq14
"""

def getscore(cat,dice):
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
    return score