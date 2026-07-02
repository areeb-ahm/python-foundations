"""
The game() function in a program lets a user play a game and returns the score
as an integer. You need to read a file ‘Hi-score.txt’ which is either blank or
contains the previous Hi-score. You need to write a program to update the Hiscore whenever the game() function breaks the Hi-score.
"""

import random

def game():
    score = random.randint(1, 100)
    with open("hi_score.txt") as f:
        hi_score = f.read()

        if hi_score == "":
            hi_score = 0

        hi_score = int(hi_score)
        
        if score > hi_score:
            hi_score = score
            with open("hi_score.txt", "w") as f2:
                f2.write(str(hi_score))

game()