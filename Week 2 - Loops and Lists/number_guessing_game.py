import random
import time

print("Number Guessing Game")

number = random.randint(1,100)  # random number is stored here between 1 to 100

# Initialy False, after guessing the number it becomes true
found = False 

# While loop to run until the number is not guessed
while not found:
    try:
        # User Input to guess the number
        guess = int(input("\nGuess Number Between (1 - 100) : "))

        # Condition 1 - IF the user guess is less than random number
        if guess < number:
            time.sleep(0.5)
            print("Too Low")

        # Condition 2 - IF the user guess is greater than random number
        elif guess > number:
            time.sleep(0.5)
            print("Too High")

        # Condition 3 - IF the user guess is equal to random number
        elif guess == number:
            print("Correct Guess!")
            found = True

        else:
            time.sleep(0.5)
            print("Enter a number between 1 to 100")
            
    except Exception as e:
        print("ERROR : ", e)

 