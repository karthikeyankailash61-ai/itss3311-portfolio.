# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 3: Guess the Secret Number
# Student Name: Kailash Karthikeyan
# Date: 9/14/2026
# File: guess_secret_number.py
#
# Description:
# Player keeps guessing a secret number until correct.
# Reports too high/too low after each guess, and the
# total number of attempts once they succeed.
# Uses: variables, input(), int(), while loop, if/elif/else
# =========================================================

#sets the secret number to 50
secret = 50
#sets attempts to guess said number to 0
attempts = 0

#asks the user for their guess of the secret number and casts it as an integer and stores it as a variable
guess = int(input("Enter your guess: "))

#runs the while loop until the user's guess matches the secret number
while guess != secret:
    #increments the attempt number each try
    attempts = attempts +1
    #if the user guesses less than the secret number it prints it's too low and prompts the user to guess again
    if guess < secret:
        print("Too low.")
     #if the user guesses more than the secret number it prints it's too high and prompts the user to guess again
    else:
        print("Too high.")
    #propmpts the user to guess again and casts their guess as an integer and stores it as a variable 
    guess = int(input("Enter your guess: "))
#increments the attempt count for the final attempt to count it
attempts = attempts + 1
#prints the completion statement saying the user found the number and lists how many attempts they took.
print("You got it! It took you", attempts, "attempts.")
