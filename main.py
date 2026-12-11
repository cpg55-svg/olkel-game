import random
from scrape import wordlist
from colorama import Back, Fore, init

init(autoreset=True)

COLORS = {0: Back.LIGHTBLACK_EX, 1: Back.YELLOW, 2: Back.GREEN}

key = random.choice(wordlist)

scores = [0,0,0,0,0]
turns = 0
win = False
input_results = []

print("Welcome to Ólkel---the Kalamandir version of Wordle!")
print("Jursávzine Ólkelek---njerke Guórdeli Kalamandir!")

def show(guess, scores):
    for letter, s in zip(guess, scores):
        print(COLORS[s] + Fore.BLACK + " " + letter.upper() + " ", end="")
    print()

def turn():
    global scores
    global turns
    global win

    user_input = input("Input your word here: ").lower()

    if user_input not in wordlist:
        print(user_input + " is not a valid word. Try again.")
    elif len(user_input) != 5:
        print("Your word must have 5 letters. Try again.")
    else:
        turns += 1
        key_copy = list(key)
        scores = [0,0,0,0,0] #Reset scores for new turn
        for i in range(5): #Print correct letters
            if user_input[i] == key[i]:
                scores[i] = 2
                key_copy[i] = ""
        for j in range(5): #Print "yellow" letters
            if user_input[j] in key_copy and scores[j] != 2:
                scores[j] = 1
                key_copy.remove(user_input[j])
        show(user_input,scores)

    if user_input == key:
        win = True

while (win == False) and (turns < 6):
    turn()

if (turns == 6) and (win == False):
    print("You lost. The word was " + key + ".")

if (win == True) and (turns == 1):
    print("Congratulations! You correctly guessed " + key + " in 1 turn.")

elif (win == True) and (turns >= 1):
    print("Congratulations! You correctly guessed " + key + " in " + str(turns)
        + " turns.")
