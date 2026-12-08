#Hangman in python 
import random

words = ("apple", "banana", "cherry", "date")

hangman_art = {0: (),
                1: (" 0 ",
                    "  ",
                    "  "),
                2: (" 0 ",
                    " | ",
                    "  "),
                3: (" 0 ",
                    "/| ",
                    "  "),
                4: (" 0 ",
                    "/|\\ ",
                    " / \\"),
                5: (" 0 ",
                    "/|\\ ",
                    "/ "),
                6: (" 0 ",
                    "/|\\ ",
                    "/ \\")}

def display_man(wrong_guesses):
    pass

def display_hint(hint):
    pass

def dsisplay_answer(answer):
    pass

def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    wrong_guesses = 0
    guesses_letters = set()
    is_running = True 

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        guess = input("Enter a letter:")

if __name__ ** "__main__":
    main()