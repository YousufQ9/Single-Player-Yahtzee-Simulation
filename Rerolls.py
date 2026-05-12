# -*- coding: utf-8 -*-
"""
Created on Tue Apr 22 03:23:06 2025

@author: myq14
"""
from collections import Counter

def yahtzee_reroll(dice):
    #Keep repeated dice and reroll others
    count = Counter(dice)
    repeated, x = count.most_common(1)[0]
    reroll = [i for i, j in enumerate(dice) if j != repeated]
    return reroll

def greedy_reroll(dice):
    #If 3 of same dice try to go for Yahtzee otherwise check if straight 
    #If no straight chance then keep 2 common otherwise keep highest value
    count= Counter(dice)
    freq = count.most_common()
    for val,count in freq:
        if count>=3:
            reroll = [i for i, j in enumerate(dice) if j != val]
            return reroll
    valid_straight = [{1,2,3,4}, {2,3,4,5}, {3,4,5,6}]
    straight_chance = [{1,2,3},{2,3,4},{3,4,5},{4,5,6}]
    for x in valid_straight:
        if x <= set(dice):
            reroll = [i for i, j in enumerate(dice) if j not in x]
            return reroll
    for x in straight_chance:
        if x <= set(dice):
            reroll = [i for i, j in enumerate(dice) if j not in x]
            return reroll
    for val,count in freq:    
        if count==2:
            reroll = [i for i, j in enumerate(dice) if j != val]
            return reroll
    reroll = [i for i, j in enumerate(dice) if j != max(dice)]
    return reroll
            