# Single-Player-Yahtzee-Simulation
Full Monte Carlo simulation of the single-player Yahtzee dice game in Python, with the goal of comparing the effectiveness of three distinct playing strategies across 100,000 simulated games each.


The project folder contains 9 `.py` files:

- **Single Player Yahtzee** - Single player game without simulation
- **Simulations** - Simulates the 3 strategies for a set number of runs, shows overall results and related statistics
- **RandomSimulation** - Contains code for Strategy 1
- **YahtzeeSpamSimulation** - Contains code for Strategy 2
- **GreedySimulation** - Contains code for Strategy 3
- **Rerolls** - Contains functions for reroll logic for 2 of the simulation strategies
- **Scores** - Initializes the upper and lower scoring tables and contains functions to update scores after every turn
- **GetScore** - Gets the score based on the passed category and dice combination
- **Dice_Art** - Contains functions to show die faces in the single-player simulation

There are 3 HTML files which show the output of the ran simulations whose results were used in the report:  
ipython (1000 runs) - For 1000 iterations  
ipython (10000 runs) - For 10,000 iterations  
ipython (100000 runs) - For 100,000 iterations
