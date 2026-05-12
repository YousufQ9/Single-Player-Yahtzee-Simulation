# -*- coding: utf-8 -*-
"""
Created on Mon Apr 21 22:25:23 2025

@author: myq14
"""
def U():
    Upper ={
            '1':None,
            '2':None,      
            '3':None,
            '4':None,
            '5':None,
            '6':None,
            'Bonus':0}
    return Upper

def L():
    Lower = {
        '7':None,
        '8':None,
        '9':None,
        '10':None,
        '11':None,
        '12':None,
        '13':None,
        'Yahtzee Bonus':0
        }
    return Lower

def Updatescores(Upper,Lower):
    scoresheet = {
        '1) Aces (Sum of all 1s)         ': Upper['1'],
        '2) Twos (Sum of all 2s)         ': Upper['2'],      
        '3) Threes (Sum of all 3s)       ': Upper['3'],
        '4) Fours (Sum of all 4s)        ': Upper['4'],
        '5) Fives (Sum of all 5s)        ': Upper['5'],
        '6) Sixes (Sum of all 6s)        ': Upper['6'],
        'Bonus                           ': Upper['Bonus'],
        '7) 3 of a Kind (Sum of all die) ': Lower['7'],
        '8) 4 of a Kind (Sum of all die) ': Lower['8'],
        '9) Full House (25)              ': Lower['9'],
        '10) Small Straight (30)         ': Lower['10'],
        '11) Large Straight (40)         ': Lower['11'],
        '12) Yahtzee (50)                ': Lower['12'],
        '13) Chance (Sum of all die)     ': Lower['13'],
        'Yahtzee Bonus (100)             ': Lower['Yahtzee Bonus']
        }
    return scoresheet