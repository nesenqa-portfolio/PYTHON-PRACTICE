#number guessing game

import random

lowest_num = 1
highest_num = 1000

answer = random.randint(lowest_num,highest_num)
#print(answer) #for testing purposes

guesses = 0 # number of tries to find the number
is_running = True

print("**********Number adivinanza game************")
print(f"Select a number between {lowest_num} and {highest_num}")

while is_running :
    guess = input("Enter your guess:")
    if guess.isdigit():
        guess = int(guess)
        guesses += 1
        if guess < lowest_num or guess > highest_num:
            print(f"Please type a number between {lowest_num} and {highest_num}, your are out of range")
        elif guess < answer:
            print("Your guess is too low, try again")
        elif guess > answer:
            print("Your guess is too high, try again")
        else:
            print(f"Congratulations! You guessed the number {answer} in {guesses} tries")
            is_running = False
    else:
        print("INVALID INPUT")
        print(f"Please type a number between {lowest_num} and {highest_num}")