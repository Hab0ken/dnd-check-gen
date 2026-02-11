# Perception Check Generator by Zane Ramsey
# For use in d20 systems
# Uses numpy for pseudo-random ints (pip install numpy)
# Last Updated: 1/28/2026

import numpy as np
from tkinter import *
from tkinter import ttk

# const number of players
NUM_PLAYERS = 6
# const die size
DIE_SIZE = 20

# function for determining pass or fail and output
def randomGen(playerDict, difficultyClass):
    playerListSize = len(playerDict)

    # generate array of random ints between 1-20 with 1 value per player
    randomArray = np.random.randint(low = 1, high = 21, size = playerListSize) 

    # iterate through each player, determine final result, print result
    i = 0
    passOrFail = "Pass"
    for key, value in playerDict.items():
        dieResult = randomArray[i] + value
        if dieResult >= int(difficultyClass):
            passOrFail = "Pass"
        else:
            passOrFail = "Fail"
        print(f"{key:<{10}} | {passOrFail:<5} | {dieResult}")
        i += 1


# player dict
# use perception (or relevant skill) modifier as dict value
# e.g. a +1 modifier should be 1, -3 modifier should be -3, etc.
# eventually will optionally accept user input rather than manual entry
playerList = {
    "Leef": 1,
    "Ovak": 1,
    "Bryne": 1,
    "Miika": 1,
    "Avani": 1,
    "Alyva": 1
}
    
# runtime for user input
run = True
while run:
    userInput = input("input dc (difficulty class) as number, or input 'n' to stop ")
    if userInput == "n":
        run = False
    else:
        print("-----------------------------------------------------------")
        randomGen(playerList, userInput)
        print("-----------------------------------------------------------")
        
        
'''
TODO:

- add luck helper (e.g. store rolls, after two many 20s or 1s add bonuses/penalties)
- implement GUI
- use text file for player list input

'''