import random
import time

# -------------------------
# DIFFICULTY SETTINGS
# -------------------------
difficulty = {
    "easy":    {"range": (1, 50),   "attempts": 7, "time": 10},
    "medium":  {"range": (1, 100),  "attempts": 5, "time": 10},
    "hard":    {"range": (1, 500),  "attempts": 4, "time": 10}
}

levels = ["easy", "medium", "hard"]   # order for auto progression

print("🎮 Welcome to the Guessing Game!")
choice = input("Choose difficulty (easy/medium/hard): ").lower()

if choice not in difficulty:
    print("Wrong input. Exit.")
    quit()

current_level = choice

# -------------------------
# MAIN GAME LOOP
# -------------------------
while True:

    # If we finished hard → create dynamic range
    if current_level not in difficulty:
        # dynamic difficulty scaling
        low = 1
        high = dynamic_range
        attempts = max(3, int(dynamic_range ** 0.5))  # smarter scaling
        time_limit = 120
    else:
        settings = difficulty[current_level]
        low, high = settings["range"]
        attempts = settings["attempts"]
        time_limit = settings["time"]

    # Generate secret number
    secret = random.randint(low, high)
    start = time.time()

    print(f"\n▶ LEVEL: {current_level.upper()}")
    print(f"Guess the number between {low} and {high}.")
    print(f"You have {attempts} attempts and {time_limit} seconds.\n")

    # -------------------------
    # GUESS LOOP
    # -------------------------
    while attempts > 0:

        elapsed = time.time() - start
        remaining = time_limit - int(elapsed)

        if remaining <= 0:
            print("⏳ Time's up!")
            break

        print(f"Time left: {remaining}s")

        try:
            guess = int(input("Enter your guess: "))
        except:
            print("Invalid number!")
            continue

        if guess == secret:
            print("🎉 Correct! You won this level!")
            break
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")

        attempts -= 1
        print(f"Attempts left: {attempts}\n")

    # If player fails
    if attempts == 0 or remaining <= 0:
        print(f"❌ You lost! The number was: {secret}")
        print("Game Over!")
        break

    # -------------------------
    # LEVEL UP SYSTEM
    # -------------------------
    print("\n🔥 LEVEL COMPLETE! Moving to next difficulty...")

    # If we are at easy or medium
    if current_level in levels and current_level != "hard":
        idx = levels.index(current_level)
        current_level = levels[idx + 1]

    # If we finished HARD → create DYNAMIC level
    elif current_level == "hard":
        current_level = "extreme"
        dynamic_range = 1000  # starting large range
        print("⚠️ Welcome to EXTREME MODE!")

    # EXTREME MODE LEVEL UP → increase range each win
    elif current_level == "extreme":
        dynamic_range *= 2
        print(f"🚀 Range increased! New range: 1 to {dynamic_range}")

    # Ask user whether to continue
    play_more = input("\nContinue to next level? (y/n): ").lower()
    if play_more != "y":
        print("Thanks for playing!")
        break
