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
    #the code above can be shortened using the following logic
    if((computer - you) ==-1 or (computer - you) ==2):
        print("You lose")
    else:
        print("You win")