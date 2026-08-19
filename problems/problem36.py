# The game () function in a program lets a user play a game and returns the score as an integer. You need to read a file 'Hi-score.txt' which is eiter blank or contains the previous Hi-score. You need to write a program to update the Hi-core whenever the game () function breaks the Hi-score

import random 

def game():
    print("You are playing the game..")
    score = random.randint(1, 62)
    # fetch the high score:
    with open("hi_score.txt") as f:
        hi_score = f.read()
        if (hi_score != ""):
            hi_score = int(hi_score)

        else:
            hi_score = 0

    print (f"Your score: {score}")
    if(score> hi_score):
        # write this hiscore to the file 
        with open ("hi_score.txt", "w") as f:
            f.write(str(score))

    return score

game()


    
        