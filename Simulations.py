# -*- coding: utf-8 -*-
"""
Created on Tue Apr 22 00:00:28 2025

@author: myq14
"""
from RandomSimulation import RandomSim
from YahtzeeSpamSimulation import YahtzeeSpamSim
from GreedySimulation import GreedySim
import matplotlib.pyplot as plt
import statistics
from collections import defaultdict

strategies = {'Random Strategy': RandomSim,'Spamming Yahtzee Strategy':YahtzeeSpamSim,'Greedy Strategy':GreedySim}
results={}
avgcat={}
runs = 100000

for strategy,simulation in strategies.items():
    totalscores = []
    cat = defaultdict(list)
    scoringcat = ['Aces','Twos','Threes','Fours','Fives','Sixes','Upper Bonus',
            '3 of a Kind','4 of a Kind','Full House','Small Straight','Large Straight',
            'Yahtzee','Chance','Yahtzee Bonus']
    upperbonuses = 0
    yahtzees = 0
    yahtzeebonuses = 0
    
    for i in range(runs):
        scoresheet = simulation()
        totalscores.append(sum(simulation().values()))
        for c in scoresheet.keys():
            cat[c].append(scoresheet[c])
        
        if scoresheet['Bonus                           ']==35:
            upperbonuses+=1
        if scoresheet['12) Yahtzee (50)                ']==50:
            yahtzees+=1
        if scoresheet['Yahtzee Bonus (100)             ']>0:
            yahtzeebonuses+=int(scoresheet['Yahtzee Bonus (100)             ']/100)
    # print(cat)
        
    results[strategy] = {
        'Average Score':sum(totalscores)/runs,
        'Standard Deviation':statistics.pstdev(totalscores),
        'Highest Score':max(totalscores),
        'Lowest Score':min(totalscores),
        'Upper Bonuses':upperbonuses,
        'Yahtzees':yahtzees,
        'Yahtzee Bonuses':yahtzeebonuses,
        'Total Scores':totalscores}

    avgcat[strategy] = {category: sum(scores) /runs for category, scores in zip(scoringcat, cat.values())}
averages=[]
print(f'\nThe average scores across each category of the three used strategies after {runs} runs:')
for strat in avgcat:
    print()
    print(strat,':\n')
    for key, value in avgcat[strat].items():
        print(f"{key}: {value}")
    
print(f'\nComparison of the overall results of the three used strategies after {runs} runs:')
for strat in results:
    print()
    print(strat,':')
    print(f"  Average Score             : {results[strat]['Average Score']:.2f}")
    print(f"  Standard Deviation        : {results[strat]['Standard Deviation']:.2f}")
    print(f"  Highest Score             : {results[strat]['Highest Score']}")
    print(f"  Lowest Score              : {results[strat]['Lowest Score']}")
    print(f"  Number of Upper Bonuses   : {results[strat]['Upper Bonuses']}/{runs}")
    print(f"  Number of Yahtzees        : {results[strat]['Yahtzees']}/{runs}")
    print(f"  Number of Yahtzee Bonuses : {results[strat]['Yahtzee Bonuses']}/{runs}")
    averages.append(results[strat]['Average Score'])
    
    plt.hist(results[strat]['Total Scores'], bins=30, edgecolor='black')
    plt.title(f"{strat} Score Histogram")
    plt.xlabel("Total Score")
    plt.ylabel("Frequency")
    plt.show()

strats = list(results.keys())
plt.figure(figsize=(8, 6))
plt.bar(strats, averages)
plt.ylabel("Average Score")
plt.title(f"Comparison of Average Scores after {runs} runs")
plt.show()
