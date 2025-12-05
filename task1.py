import random

# simple number guessing game with 3 attempts

print("Welcome to the Number Guessing Game!")
print("You have 3 chances to guess the number between 1 and 10.\n")

# random number chosen by the computer
secret_number = random.randint(1, 10)

# loop for 3 attempts
for attempt in range(1, 4):
    print("Attempt", attempt)
    guess = int(input("Enter your guess: "))

    # checking the guess
    if guess == secret_number:
        print("Great! You guessed it right!")
        break
    
    # giving hints
    difference = abs(secret_number - guess)

    if difference <= 2:
        near_or_far = "You are very close."
    else:
        near_or_far = "You are far from the number."

    if guess > secret_number:
        print("Too high.", near_or_far, "\n")
    else:
        print("Too low.", near_or_far, "\n")

else:
    # runs only if all attempts fail
    print("Sorry, you've used all attempts.")
    print("The correct number was:", secret_number)
