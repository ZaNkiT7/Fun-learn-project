# To make this game repeat multiple times or run infinitely, you have several options:
#
# Option 1 - Using while True for infinite loop:
# while True:
#     [indent all existing code]
#     play_again = input("Want to play again? (y/n): ")
#     if play_again.lower() != 'y':
#         break
#
# Option 2 - Set number of rounds:
# rounds = int(input("How many rounds do you want to play? "))
# for _ in range(rounds):
#     [indent all existing code]
#
# Option 3 - Play until score threshold:
# player_score = 0
# while player_score < 5:  # Play until 5 wins
#     [indent all existing code]
#     if "You win" printed:
#         player_score += 1
#
# To use any of these options:
# 1. Copy all the existing code
# 2. Add the loop structure of your choice before the code
# 3. Indent all the existing code under the loop
# 4. Add any necessary exit conditions

# Import the random module to generate computer's choice
import random

# Game values representation:
# 1 = snake
# -1 = water
# 0 = gun

# Computer randomly chooses between water (-1), gun (0), or snake (1)
computer = random.choice([-1, 0, 1])

# Get user input (s for snake, w for water, g for gun)
youstr = (input("Enter your choice:"))

# Dictionary to convert user input to numerical values
youDict = {"s": 1, "w": -1, "g": 0}  # s=snake, w=water, g=gun

# Dictionary to convert numerical values back to words for display
reversedict = {-1: "water", 0: "gun", 1: "snake"}

# Convert user's choice to numerical value
you = youDict[youstr]

# Display both choices
print(f" You Chose {reversedict[you]}\nComputer chose {reversedict[computer]}")

# Check if it's a tie
if (you == computer):
    print("It's a tie")
else:
    # Game logic for determining winner:
    # Snake drinks Water: Snake wins
    if((computer - you) ==-1 or (computer - you) ==2):
        print("You lose")
    else:
        print("You win")
    # if (computer == -1 and you == 1):
    #     print("You win")
    # # Water puts out Gun: Water wins
    # elif (computer == -1 and you == 0):
    #     print("You lose")
    # # Snake drinks Water: Snake wins
    # elif (computer == 1 and you == -1):
    #     print("You lose")
    # # Gun kills Snake: Gun wins
    # elif (computer == 1 and you == 0):
    #     print("You Win")
    # # Snake is killed by Gun: Gun wins
    # elif (computer == 0 and you == 1):
    #     print("You lose")
    # # Water puts out Gun: Water wins
    # elif (computer == 0 and you == -1):
    #     print("You Win")
    # else:
    #     print("Something went wrong")
    