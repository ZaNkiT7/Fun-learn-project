import random
n= random.randint(1,100)
a=-1
guesses=1
while(a!=n):
    a=int(input("Guess the number: "))
    if(a>n):
        print("Lower Number Please")
        guesses+=1
    elif(a<n):
        print("Greater Number Please")
        guesses+=1
            
print(f"you Have guessed the number {n} correctly in {guesses} number")            