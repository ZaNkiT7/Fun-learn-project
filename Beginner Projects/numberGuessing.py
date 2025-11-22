import random
number = random.randint(1, 100)
guess = None
while guess != number:
    guess = int(input("Guess a number between 1 & 100: "))
    if guess<number:
        print("Too Low")
    elif guess>number:
        print("too High")
        
    else:
        print("Correct")
print("Game over")