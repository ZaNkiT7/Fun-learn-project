import speech_recognition as sr
import pyttsx3
import winsound

r = sr.Recognizer()
talk = pyttsx3.init()

def speak(txt):
    talk.say(txt)
    talk.runAndWait()

while True:
    with sr.Microphone() as mic:
        print("\nCalibrating microphone...")
        r.adjust_for_ambient_noise(mic, duration=1)

        print("🎤 READY! Listening...")
        speak("Speak your calculation now or say stop to exit.")
        winsound.Beep(1000, 200)

        audio = r.listen(mic)

    print("🎤 Listening stopped. Processing...")
    speak("Processing")

    try:
        text = r.recognize_google(audio)
        print("You said:", text)

        # exit by voice
        if "stop" in text.lower():
            speak("Stopping. Goodbye.")
            print("Program ended.")
            break

        result = eval(text)

        # PRINT result
        print("Result:", result)

        # SPEAK result
        speak(f"The result is {result}")

    except:
        print("Sorry, I didn't understand.")
        speak("Sorry, I did not understand.")

# def add(a,b): return a+b
# def sub(a,b): return a-b
# def mul(a,b): return a*b
# def div(a,b):return a/b

# print("Select Operation :+-*/")
# choice= input("Enter the choice")
# 
# num1= float(input("Enter a number:"))
# num2= float(input("Enter a number:"))
# if choice == '+':
#     print((add num1,num2))
# elif choice == '-':
#     print((sub num1,num2))
# elif choice == '*':
#     print((mul num1,num2))   the error here is caused by simply taking the functions inside the bracked they are 
# elif choice == '/':           command and not the function to be worked on 
#     print((div num1,num2))
# else:
#     print("Invalid Input")
    
    
'''   
def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b

print("Select Operation: +  -  *  /")
choice = input("Enter your choice: ")

num1 = float(input("Enter number 1: "))
num2 = float(input("Enter number 2: "))

if choice == '+':
    print("Result:", add(num1, num2))
elif choice == '-':
    print("Result:", sub(num1, num2))
elif choice == '*':
    print("Result:", mul(num1, num2))
elif choice == '/':
    print("Result:", div(num1, num2))
else:
    print("Invalid Input") '''

# import tkinter as tk

# a = float(input("A: "))
# b = float(input("B: "))
# op = input("Op (+-*/): ")

# if op == '+': print(a+b)
# elif op == '-': print(a-b)
# elif op == '*': print(a*b)
# elif op == '/': print(a/b)
# else: print("Invalid")

def add(a,b): return a+b
def sub(a,b): return a-b
def mul(a,b): return a*b
def div(a,b): return a/b

ops = {'+': add, '-': sub, '*': mul, '/': div}

a = float(input("A: "))
b = float(input("B: "))
op = input("Op: ")

print(ops[op](a,b) if op in ops else "Invalid")

while True:
    op = input("Op (+-*/ q=quit): ") # adds loop so it continue
    if op == 'q': break
    a = float(input("A: "))
    b = float(input("B: "))
    print(eval(f"{a}{op}{b}"))
try:
    a = float(input("A: "))
    b = float(input("B: "))
    op = input("Op: ")
    print(eval(f"{a}{op}{b}"))
except ZeroDivisionError: # zero error fixed
    print("Can't divide by zero")
except:
    print("Error")


#history added
history = []

while True:
    op = input("Op (+-*/ h=history q=quit): ")
    if op == 'q': break
    if op == 'h':
        print(history)
        continue

    a = float(input("A: "))
    b = float(input("B: "))
    ans = eval(f"{a}{op}{b}")
    history.append(ans)
    print("Ans:", ans)

